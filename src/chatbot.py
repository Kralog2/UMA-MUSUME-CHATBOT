"""
Sistema conversacional: une el clasificador entrenado con el gestor de diálogo.
"""
import json
import re
from dataclasses import dataclass, field
from pathlib import Path

import joblib

from src.conocimiento import BaseConocimiento, texto_busqueda
from src.gestor_dialogo import CON_CONTEXTO, ETIQUETAS, REEMPLAZO, RELLENO, USAN_NOMBRE, GestorDialogo
from src.preprocesamiento import TOKEN_ENTIDAD

RAIZ = Path(__file__).resolve().parents[1]
REINICIO = re.compile(r"^\s*/?(reiniciar|reinicia|reset|nueva conversacion|empezar de nuevo|"
                      r"borrar contexto|olvida todo|empecemos de nuevo)\s*$")
CONFIANZA_ALTA = 0.80       # por encima, el clasificador decide solo
PROB_MIN_DESEMPATE = 0.10   # probabilidad mínima de una intención alternativa para desempatar
SIN_ACLARACION = {"saludo", "despedida", "fuera_dominio"}
PROB_MIN_RESPALDO = 0.25    
LARGO_MIN_RESPALDO = 6
INTENCIONES_ESCENARIO = {"info_escenario", "mejor_escenario"}
CONFIANZA_MEDIA = 0.50      
# Respuestas cortas a una pregunta del bot.
AFIRMACION = re.compile(r"(si|sip|simon|claro|exacto|correcto|eso|esa|ese|ella|asi es|afirmativo|ok|okay|va|"
                        r"dale|por favor|porfa|obvio|de acuerdo|me interesa|quiero|si quiero|si por favor|"
                        r"si porfa|si claro|claro que si|si gracias|si dale|sale|orale|venga)"
                        r"( por favor| porfa| gracias| explicame| dime| cuentame| adelante)?")
NEGACION = re.compile(r"(no|nop|nel|no gracias|nada|ninguna|ninguno|asi esta bien|estoy bien|despues|luego)( gracias)?")

EJEMPLOS = re.compile(r"(dame |dime |pon |muestrame |tienes )?(unos |algunos |algun )?ejemplos?( de preguntas)?|"
                      r"que (te )?puedo preguntar(te)?|que sabes( hacer)?|que preguntas (te )?puedo hacer|"
                      r"en que me (puedes|podrias) ayudar|que (cosas )?puedes hacer")

PARA_QUE = re.compile(r"(y )?(para que|pa que|de que) (me |nos |te |le )?(sirve|sirven|serviria|vale)"
                      r"( eso| esto| jugarlo| jugarla| jugarlas| hacerlo)?")

HIPOTETICO = re.compile(r"^\s*(y )?(si|que tal si|y si|ahora|y ahora)\b.*\b(quisiera|quiero|quieres|fuera|fuese|sea|"
                        r"seria|usara|uso|jugara|juego|cambio|cambiara)\b")

ORDINAL_ANIO = re.compile(r" (primer|primero|primera|segundo|segunda|tercer|tercero|tercera|ultimo|ultima) ")

POR_QUE = re.compile(r"(y )?(por que|porque|y eso por que|como asi|y eso|por que lo dices|por que dices eso)")

ORDINALES = {"1": 0, "primera": 0, "primero": 0, "la primera": 0, "el primero": 0, "2": 1, "segunda": 1, "segundo": 1,
             "la segunda": 1, "el segundo": 1, "3": 2, "tercera": 2, "tercero": 2, "la tercera": 2, "4": 3,
             "cuarta": 3, "la cuarta": 3, "5": 4, "quinta": 4, "la quinta": 4}

PALABRAS_OPCION = {"info_personaje": ["personaje", "uma", "umas", "ficha"], "stats_funcion": ["stat", "stats", "estadistica"],
                   "cartas_soporte": ["carta", "cartas", "soporte"], "habilidades_comprar": ["habilidad", "habilidades", "skill"],
                   "info_escenario": ["escenario", "escenarios", "ura", "unity"]}
TEMAS_OFERTA = {"info_personaje": "personajes", "stats_funcion": "stats", "cartas_soporte": "cartas de soporte",
                "habilidades_comprar": "habilidades", "info_escenario": "escenarios"}
PREGUNTA_NUEVA = re.compile(r" (explicame|explica|explicas|que es|que son|como funciona|como funcionan|de que se trata|"
                            r"en que consiste|hablame) ")
CONFIANZA_ANAFORA = 0.98        
MAX_PALABRAS_CONTINUACION = 8
SUSTANTIVOS_TEMA = re.compile(r" (carta|cartas|mazo|deck|soporte|soportes|support|uma|umas|personaje|personajes|"
                              r"corredora|corredoras|habilidad|habilidades|skill|skills|stat|stats|carrera|carreras|"
                              r"calendario|escenario|escenarios|herencia|legado|item|items|objeto|objetos) ")


@dataclass
class Respuesta:
    texto: str
    intencion: str
    confianza: float = None
    origen: str = "clasificador"   
    candidatas: list = field(default_factory=list)
    correcciones: list = field(default_factory=list)   

def lista_nombres(nombres):
    nombres = list(dict.fromkeys(nombres))
    return nombres[0] if len(nombres) == 1 else ", ".join(nombres[:-1]) + " y " + nombres[-1]


class Chatbot:
    def __init__(self, ruta_modelo=None, semilla=None):
        ruta_modelo = Path(ruta_modelo or RAIZ / "models" / "modelo.joblib")
        self.modelo = joblib.load(ruta_modelo)
        meta = json.loads((ruta_modelo.parent / "metadata.json").read_text(encoding="utf-8"))
        self.umbral = meta["umbral_confianza"]
        self.margen = meta["margen_ambiguedad"]
        self.kb = BaseConocimiento(semilla=semilla)
        self.gestor = GestorDialogo(self.kb)
        palabras = self.modelo.named_steps["tfidf"].transformer_list[0][1]
        self.vocabulario = {t for t in palabras.vocabulary_ if " " not in t}

    #empieza el clasificador
    def clasificar(self, texto):
        """Devuelve [(intención, probabilidad), ...] ordenado de mayor a menor."""
        proba = self.modelo.predict_proba([texto])[0]
        orden = proba.argsort()[::-1]
        return [(self.modelo.classes_[i], float(proba[i])) for i in orden]

    def palabras_desconocidas(self, texto):
        normal = self.modelo.named_steps["normalizar"].transform([texto])[0].split()
        return [w for w in normal if w not in self.vocabulario and len(w) > 2 and w != TOKEN_ENTIDAD]

    def _solo_nombre(self, texto):
        normal = self.modelo.named_steps["normalizar"].transform([texto])[0].split()
        resto = [w for w in normal if w not in RELLENO]
        return resto == [TOKEN_ENTIDAD]

    #aclaraciones pendientes
    def _resolver_pendientes(self, texto):
        ctx = self.gestor.ctx
        t = texto_busqueda(texto).strip()
        if ctx["opciones"]:
            opciones, original = ctx["opciones"]
            ctx["opciones"] = None
            elegida = None
            if t in ORDINALES and ORDINALES[t] < len(opciones):
                elegida = opciones[ORDINALES[t]]
            else:
                
                puntos = []
                for op in opciones:
                    claves = {w[:5] for w in ETIQUETAS[op].split() if len(w) > 3} | \
                             {w[:5] for w in PALABRAS_OPCION.get(op, [])}
                    puntos.append((len({w[:5] for w in t.split() if len(w) > 2} & claves), op))
                mejor = max(puntos, key=lambda x: x[0])
                if mejor[0]:
                    elegida = mejor[1]
            if elegida:
                return Respuesta(self.gestor.ejecutar(elegida, original), elegida, origen="aclaracion")
        
        if (AFIRMACION.fullmatch(t) and not ctx["oferta"] and not ctx["opciones"] and not ctx["uma_o_carta"]
                and not ctx["pendiente"]):
            return Respuesta(self.kb.respuesta("_oferta_abierta"), "_oferta", origen="aclaracion")
        if EJEMPLOS.fullmatch(t):
            ctx["oferta"] = None
            return Respuesta(self.kb.respuesta("_ejemplos"), "_ejemplos", origen="aclaracion")
        mazo = ctx.get("mazo")
        if (mazo and ctx["ultima_intencion"] == "cartas_recomendadas"
                and (POR_QUE.fullmatch(t) or re.search(r"(por que|porque) (estas|esas|estos|esos|me recomiendas|"
                                                       r"elegiste|escogiste|las elegiste|recomiendas)", t))):
            ctx["oferta"] = None  
            return Respuesta("Las elegí así: " + mazo["razones"], "cartas_recomendadas", origen="contexto")
        if POR_QUE.fullmatch(t):
            ctx["oferta"] = None
            return self._por_que()
        if PARA_QUE.fullmatch(t) and ctx["ultima_intencion"]:
            ctx["oferta"] = None
            return self._para_que()
        oferta, ctx["oferta"] = ctx["oferta"], None
        if oferta and AFIRMACION.fullmatch(t):
            return self._aceptar_oferta(oferta)
        if oferta and NEGACION.fullmatch(t):
            return Respuesta(self.kb.respuesta("_oferta_rechazada"), "_oferta", origen="aclaracion")
        if ctx["uma_o_carta"]:
            nombre = ctx["uma_o_carta"]
            ctx["uma_o_carta"] = None
            if re.search(r"\b(carta|soporte|support|cartas)\b", t):
                return Respuesta(self.gestor.ejecutar("info_carta", nombre), "info_carta", origen="aclaracion")
            if re.search(r"\b(uma|personaje|ficha|chica|ella)\b", t):
                return Respuesta(self.gestor.ejecutar("info_personaje", nombre), "info_personaje",
                                 origen="aclaracion")
        if ctx["pendiente"] and ctx["pendiente"].get("sugerencia"):
            p = ctx["pendiente"]
            ctx["pendiente"] = None
            if AFIRMACION.fullmatch(t):
                return Respuesta(self.gestor.ejecutar(p["intencion"], p["sugerencia"]), p["intencion"],
                                 origen="aclaracion")
        if ctx["pendiente"]:
            p = ctx["pendiente"]
            if p["falta"] == "escenario" and not self.kb.escenario(texto):
                m = re.search(r"\b(primero|primer|1|segundo|2|ura|unity)\b", t)
                if m:
                    texto = "ura finale" if m.group(1) in ("primero", "primer", "1", "ura") else "unity cup"
            completa = {"personaje": bool(self.kb.personajes(texto)), "escenario": bool(self.kb.escenario(texto)),
                        "carta": bool(self.kb.cartas(texto))}[p["falta"]]
            ctx["pendiente"] = None
            if completa:
                return Respuesta(self.gestor.ejecutar(p["intencion"], texto), p["intencion"], origen="contexto")
        return None

    def _por_que(self):
        
        ultimo = self.gestor.historial[-1]["intencion"] if self.gestor.historial else None
        if ultimo in (None, "_desconocido", "_ambiguo", "_vacio"):
            return Respuesta(self.kb.respuesta("_porque_sin_contexto"), "_porque_sin_contexto", origen="contexto")
        return Respuesta(self.gestor.ejecutar("pedir_mas_detalle", ""), "pedir_mas_detalle", origen="contexto")

    def _para_que(self):
        
        anterior, tema = self.gestor.ctx["ultima_intencion"], self.gestor.ctx["tema"]
        cats = self.kb.categorias(anterior)
        if tema:
            for verbo in ("sirve", "sirven"):
                consulta = f"para que {verbo} {tema['titulo']}"
                if any("para que" in str(f["synonym"]) for f in self.kb.conocimiento(consulta, cats)):
                    return Respuesta(self.gestor.ejecutar(anterior, consulta), anterior, origen="contexto")
        return Respuesta(self.gestor.ejecutar("pedir_mas_detalle", ""), "pedir_mas_detalle", origen="contexto")

    def _aceptar_oferta(self, oferta):
        
        if oferta == "@abierta":
            return Respuesta(self.kb.respuesta("_oferta_abierta"), "_oferta", origen="aclaracion")
        if oferta.startswith("@lista:"):
            return Respuesta(self.kb.respuesta("_oferta_elegir", opciones=oferta[len("@lista:"):]), "_oferta",
                             origen="aclaracion")
        intenciones = [i for i in oferta.split("|") if i]
        if len(intenciones) == 1:
            return Respuesta(self.gestor.ejecutar(intenciones[0], ""), intenciones[0], origen="aclaracion")
        self.gestor.ctx["opciones"] = (intenciones, "")
        temas = [TEMAS_OFERTA.get(i, ETIQUETAS[i]) for i in intenciones]
        return Respuesta(self.kb.respuesta("_oferta_elegir", opciones=lista_nombres(temas).replace(" y ", " o ")),
                         "_oferta", origen="aclaracion")

    #main
    def responder(self, texto: str) -> Respuesta:
        texto = (texto or "").strip()
        if not texto:
            return Respuesta("Escribe tu pregunta sobre Umamusume.", "_vacio", origen="regla")
        if REINICIO.match(texto_busqueda(texto).strip()):
            self.reiniciar()
            return Respuesta(self.kb.respuesta("_reinicio"), "_reinicio", origen="regla")

        corregido, correcciones, self._sugerencias = \
            self.modelo.named_steps["normalizar"].corregir(texto)
        self.kb.ultima_oferta = None
        self.gestor.redirigida = None
        r = self._resolver_pendientes(corregido) or self._decidir(corregido)
        if getattr(self.gestor, "redirigida", None):
            r.intencion = self.gestor.redirigida
        
        self.gestor.ctx["oferta"] = self.kb.ultima_oferta
        r.correcciones = correcciones
        nombres = [self._nombre_visible(c[1]) for c in correcciones if c[2] == "nombre"]
        if nombres and r.intencion not in ("fuera_dominio", "_desconocido"):
            r.texto = f"Supongo que hablas de {lista_nombres(nombres)}. " + r.texto
        self.gestor.registrar(texto, r.intencion, r.texto, r.origen)
        return r

    def _nombre_visible(self, clave):
        
        if clave in self.kb._personajes:
            return self.kb._personajes[clave]
        ids = self.kb._cartas.get(clave)
        if ids:
            return self.kb.cards.loc[ids[0], "card"].split(" (")[0]
        return clave.title()

    def _decidir(self, texto):
        ctx = self.gestor.ctx
        candidatas = self.clasificar(texto)
        (i1, p1), (i2, p2) = candidatas[0], candidatas[1]
        top = candidatas[:3]

        tb = f" {texto_busqueda(texto)} "
        anterior = ctx["ultima_intencion"]

        
        if REEMPLAZO.search(tb) and (self.kb.cartas(texto) or ctx.get("mazo") or
                                     (ctx["carta"] and anterior in ("info_carta", "cartas_recomendadas"))):
            if not (self.kb.preferencia_principiante(texto) or self.kb.preferencia_f2p(texto)) or self.kb.cartas(texto):
                return Respuesta(self.gestor.ejecutar("cartas_recomendadas", texto), "cartas_recomendadas",
                                 p1, "contexto", top)

        
        if (anterior == "planificar_carreras" and len(tb.split()) <= 7 and ORDINAL_ANIO.search(tb)
                and not SUSTANTIVOS_TEMA.search(tb.replace(" carreras ", " "))):
            consulta = texto if self.kb.anio(texto) else f"{texto_busqueda(texto)} ano"
            return Respuesta(self.gestor.ejecutar("planificar_carreras", consulta), "planificar_carreras",
                             p1, "contexto", top)

        
        if (anterior in CON_CONTEXTO and HIPOTETICO.search(tb) and not SUSTANTIVOS_TEMA.search(tb)
                and (self.kb.escenario(texto) or self.kb.preferencias_carrera(texto) or self.kb.anio(texto)
                     or (self.kb.personajes(texto) and anterior in USAN_NOMBRE))):
            return Respuesta(self.gestor.ejecutar(anterior, texto), anterior, p1, "contexto", top)

        
        if self.gestor.es_eliptico(texto):
            intencion = self.gestor.intencion_eliptica(texto)
            consulta = texto
            tema = ctx["tema"]
            if intencion == "info_escenario" and anterior != "info_escenario" and tema:
                consulta = f"{texto} {tema['titulo']}"   
            return Respuesta(self.gestor.ejecutar(intencion, consulta), intencion, p1, "contexto", top)

        
        if (ctx["ultima_intencion"] == "cartas_recomendadas" and p1 < CONFIANZA_ALTA
                and (self.kb.preferencia_principiante(texto) or self.kb.preferencia_f2p(texto))):
            return Respuesta(self.gestor.ejecutar("cartas_recomendadas", texto), "cartas_recomendadas",
                             p1, "contexto", top)

        
        tope = 0.0 if SUSTANTIVOS_TEMA.search(tb) or PREGUNTA_NUEVA.search(tb) else CONFIANZA_ANAFORA
        if (anterior and anterior != i1 and p1 < tope
                and len(texto_busqueda(texto).split()) <= MAX_PALABRAS_CONTINUACION
                and not self.kb.personajes(texto) and not self.kb.cartas(texto)):
            ev_anterior = self.kb.evidencia(texto, self.gestor.categorias_seguimiento(anterior))
            ev_otras = [self.kb.evidencia(texto, self.kb.categorias(i)) for i, _ in candidatas[:3] if i != anterior]
            if (ev_anterior and ev_anterior > self.kb.evidencia(texto, self.kb.categorias(i1))
                    and ev_anterior >= max(ev_otras, default=0)):
                return Respuesta(self.gestor.ejecutar(anterior, texto), anterior, p1, "contexto", top)

        
        nombres = self.kb.menciona_nombre(texto)
        if self._solo_nombre(texto):
            es_uma, es_carta = bool(self.kb.personajes(texto)), bool(self.kb.cartas(texto))
            if es_uma and es_carta:
                ctx["uma_o_carta"] = texto
                return Respuesta(self.kb.respuesta("_uma_o_carta", nombre=self.kb.personajes(texto)[0]),
                                 "_uma_o_carta", p1, "aclaracion", top)
            intencion = "info_personaje" if es_uma else "info_carta"
            return Respuesta(self.gestor.ejecutar(intencion, texto), intencion, p1, "regla", top)

        
        tb = texto_busqueda(texto)
        if (re.search(r" quien(es)? (es|son|era|fue) ", tb) and not nombres
                and not re.search(r" (mejor|mejores|recomiend\w*|conviene|facil|creador|creo|hizo|desarroll\w*) ", tb)):
            desconocidas = self.palabras_desconocidas(texto)
            if self.kb.buscar_descripcion(texto) or (desconocidas and (p1 < self.umbral or i1 in USAN_NOMBRE | {"uma_recomendada"})):
                sugerencias = [self._nombre_visible(n) for n in self._sugerencias]
                return Respuesta(self.gestor.ejecutar("info_personaje", texto, desconocidas, sugerencias),
                                 "info_personaje", p1, "regla", top)

        
        elegida = self._desempatar(texto, candidatas[:3])
        if elegida:
            return Respuesta(self.gestor.ejecutar(elegida, texto, (), [self._nombre_visible(n) for n in self._sugerencias]),
                             elegida, dict(candidatas)[elegida], "clasificador+entidades", top)

        desconocidas = self.palabras_desconocidas(texto)
        normal = self.modelo.named_steps["normalizar"].transform([texto])[0].split()
        sin_vocabulario = not any(w in self.vocabulario for w in normal)

        
        respaldada = (p1 >= PROB_MIN_RESPALDO and
                      self.kb.evidencia(texto, self.kb.categorias(i1)) >= LARGO_MIN_RESPALDO)
        sugerencias = [self._nombre_visible(n) for n in self._sugerencias]
        if (p1 < self.umbral and not respaldada) or sin_vocabulario:
            con_nombre = [i for i, p in candidatas[:3] if i in USAN_NOMBRE and p >= PROB_MIN_DESEMPATE]
            if sugerencias and con_nombre:
                return Respuesta(self.gestor.ejecutar(con_nombre[0], texto, (), sugerencias),
                                 con_nombre[0], p1, "aclaracion", top)
            if re.search(r" quien(es)? (es|son|era|fue) ", texto_busqueda(texto)) and self.kb.buscar_descripcion(texto):
                return Respuesta(self.gestor.ejecutar("info_personaje", texto), "info_personaje", p1, "regla", top)
            con_termino = sorted(((self.kb.evidencia(texto, self.kb.categorias(i)), p, i) for i, p in candidatas[:5]
                                  if p >= 0.05 and self.kb.categorias(i)), reverse=True)
            con_termino = [c for c in con_termino if c[0] >= LARGO_MIN_RESPALDO
                           and (c[2] not in INTENCIONES_ESCENARIO or self.kb.escenario(texto))]
            if len(con_termino) == 1 or (len(con_termino) > 1 and (con_termino[0][0] > con_termino[1][0]
                                                                     or con_termino[0][1] >= 3 * con_termino[1][1])):
                i = con_termino[0][2]
                return Respuesta(self.gestor.ejecutar(i, texto), i, p1, "clasificador+entidades", top)
            if len(con_termino) > 1:
                a, b = con_termino[0][2], con_termino[1][2]
                ctx["opciones"] = ([a, b], texto)
                return Respuesta(self.kb.respuesta("_ambiguo", op1=ETIQUETAS[a], op2=ETIQUETAS[b]),
                                 "_ambiguo", p1, "aclaracion", top)
            personajes, cartas = self.kb.personajes(texto), self.kb.cartas(texto)
            if personajes and cartas:
                ctx["uma_o_carta"] = texto
                return Respuesta(self.kb.respuesta("_uma_o_carta", nombre=personajes[0]),
                                 "_uma_o_carta", p1, "aclaracion", top)
            return Respuesta(self.kb.respuesta("_fallback"), "_desconocido", p1, "clasificador", top)

        sin_termino = (i1 == "pedir_mas_detalle" or self.kb.categorias(i1)) and \
            not self.kb.evidencia(texto, self.kb.categorias(i1))
        if p1 < CONFIANZA_MEDIA and sin_termino:
            otras = sorted(((self.kb.evidencia(texto, self.kb.categorias(i)), p, i) for i, p in candidatas[1:]
                            if self.kb.categorias(i)), reverse=True)   
            if otras and otras[0][0] >= LARGO_MIN_RESPALDO:
                i = otras[0][2]
                return Respuesta(self.gestor.ejecutar(i, texto), i, dict(candidatas)[i], "clasificador+entidades", top)

        ev1 = self.kb.evidencia(texto, self.kb.categorias(i1))
        ev2 = self.kb.evidencia(texto, self.kb.categorias(i2))
        solo_uno_de_escenario = len({i1, i2} & INTENCIONES_ESCENARIO) == 1 and not self.kb.escenario(texto)
        if p1 - p2 < self.margen and not ({i1, i2} & SIN_ACLARACION) and ev1 <= ev2 and not solo_uno_de_escenario:
            ctx["opciones"] = ([i1, i2], texto)
            return Respuesta(self.kb.respuesta("_ambiguo", op1=ETIQUETAS[i1], op2=ETIQUETAS[i2]),
                             "_ambiguo", p1, "aclaracion", top)

        return Respuesta(self.gestor.ejecutar(i1, texto, desconocidas if not nombres else (), sugerencias),
                         i1, p1, "clasificador", top)

    def _desempatar(self, texto, top):
        (i1, p1) = top[0]
        if p1 >= CONFIANZA_ALTA or not self.kb.categorias(i1):
            return None
        ev1 = self.kb.evidencia(texto, self.kb.categorias(i1))
        mejor = None
        for intencion, p in top[1:]:
            if p < PROB_MIN_DESEMPATE:
                continue
            if (intencion in INTENCIONES_ESCENARIO and not self.kb.escenario(texto) and not self.kb.evidencia(
                    texto, set(self.kb.categorias(intencion)) - {"mecanica_ura", "mecanica_unity"})):
                continue   
            ev = self.kb.evidencia(texto, self.kb.categorias(intencion))
            if ev > ev1 and (mejor is None or ev > mejor[1]):
                mejor = (intencion, ev)
        return mejor[0] if mejor else None

    def reiniciar(self):
        self.gestor.reiniciar()
