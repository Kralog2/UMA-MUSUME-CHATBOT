"""
Gestor de dialogo, muestra estado de la conversacion y selecciona la respuesta para cada inntencion
"""
import re

from src.conocimiento import NIVEL_RAREZA, NOMBRE_ESCENARIO, TRADUCCION, texto_busqueda

# Etiquetas legibles para preguntar
ETIQUETAS = {
    "uma_facil_entrenar": "umas fáciles para empezar", "stats_funcion": "qué hace cada stat",
    "cartas_soporte": "qué son las cartas de soporte", "cartas_recomendadas": "cartas recomendadas",
    "distancias_aptitudes": "qué significan distancias y aptitudes",
    "distancia_pista_recomendada": "dónde conviene correr", "recompensas_items": "zapatos, estandartes y relojes",
    "mejor_escenario": "qué escenario elegir", "info_escenario": "cómo funciona un escenario",
    "herencias": "herencias", "habilidades_comprar": "qué habilidades comprar", "subir_nivel": "subir de nivel",
    "info_personaje": "la ficha de un personaje", "info_carta": "los datos de una carta",
    "pedir_mas_detalle": "más detalle del tema anterior", "saludo": "un saludo", "despedida": "una despedida",
    "fuera_dominio": "algo fuera del juego", "info_general_juego": "de qué trata el juego",
    "entrenamiento_basico": "el ciclo de entrenamiento (energía, ánimo, fallo)",
    "planificar_carreras": "qué carreras correr (extra, seguidas, fans)",
    "uma_recomendada": "qué uma conviene para una distancia, pista o estilo",
    "monedas_gacha": "monedas, tiradas y tienda",
    "modos_juego": "los modos de juego (Team Trials, Champions Meeting...)",
}
# Intenciones cuyo tema pueda seguir
CON_CONTEXTO = {"info_personaje", "distancia_pista_recomendada", "info_carta", "cartas_recomendadas",
                "info_escenario", "uma_facil_entrenar", "stats_funcion", "distancias_aptitudes",
                "recompensas_items", "herencias", "habilidades_comprar", "cartas_soporte",
                "entrenamiento_basico", "mejor_escenario", "planificar_carreras", "info_general_juego",
                "uma_recomendada", "monedas_gacha", "modos_juego", "subir_nivel"}
# Intenciones que pueden continuar con solo un nombre de uma o de carta.
USAN_NOMBRE = {"info_personaje", "distancia_pista_recomendada", "info_carta", "cartas_recomendadas",
               "uma_facil_entrenar"}
# Intenciones que filtran por distancia, pista o estilo: "front", "mile" o "tierra".
USAN_FILTROS = {"cartas_recomendadas", "uma_recomendada", "planificar_carreras", "habilidades_comprar"}
FILTROS_CARRERA = {"distancia", "pista", "estilo"}
USAN_ESCENARIO = {"cartas_recomendadas", "info_escenario", "info_carta"}
# Intenciones que ceden el turno a info_escenario si el mensaje nombra una mecánica con nombre propio.
REDIRIGIBLES = {"modos_juego", "herencias", "entrenamiento_basico", "stats_funcion", "habilidades_comprar",
                "subir_nivel", "recompensas_items", "monedas_gacha", "info_general_juego", "cartas_soporte",
                "cartas_recomendadas", "uma_recomendada", "planificar_carreras", "fuera_dominio"}
# Palabras de comparación o elección: sin ellas, "mejor escenario" en realidad pregunta qué es un escenario.
ELEGIR_ESCENARIO = re.compile(r" (mejor|mejores|conviene|convienen|recomiend\w*|elegir|elijo|escojo|empezar|empiezo|"
                              r"primero|cual|cuales|diferencia\w*|vs|versus|novato\w*|principiante\w*|nuevo|nuevos|"
                              r"facil|dificil|compar\w*) ")
REEMPLAZO = re.compile(r" (no (la |lo |las |los |le )?tengo|no cuento con|me falta|me faltan|cambiar(la|las|lo|los)?|"
                       r"cambiarla|cambio|reemplaz\w*|sustitu\w*|alternativa\w*|en vez de|en lugar de) ")
RELLENO = set("y e o tal con de del la el los las en para pero ahora entonces sobre a mi una un uno si "
              "tambien por favor ok va igual mismo caso eso esa ese seria lo le su sus al otra otro".split())
GRADOS = {"s": "S es la mejor aptitud posible", "a": "A es excelente: la uma rinde a plena capacidad",
          "b": "B es buena, con una penalización pequeña", "c": "C es regular: ya se nota la penalización",
          "d": "D es baja", "e": "E es mala", "f": "F es muy mala",
          "g": "G es la peor aptitud: casi imposible ganar así"}


def frase(texto) -> str:
    """Termina un texto con un solo punto."""
    texto = str(texto).strip()
    return texto if texto.endswith((".", "!", "?")) else texto + "."


def lista(items) -> str:
    items = list(items)
    return items[0] if len(items) == 1 else ", ".join(items[:-1]) + " y " + items[-1]


class GestorDialogo:
    def __init__(self, kb):
        self.kb = kb
        self.intents = kb.intents
        self.reiniciar()

    #estados
    def reiniciar(self):
        self.ctx = {
            "ultima_intencion": None, "personaje": None, "carta": None, "escenario": None, "lb": None,
            "tema": None, "pendiente": None, "opciones": None, "uma_o_carta": None, "turnos": 0,
            "oferta": None, "mazo": None,
        }
        self.historial = []

    def registrar(self, usuario, intencion, respuesta, origen):
        self.ctx["turnos"] += 1
        self.historial.append({"usuario": usuario, "intencion": intencion, "origen": origen, "bot": respuesta})
        if intencion in CON_CONTEXTO:
            self.ctx["ultima_intencion"] = intencion

    def _tema(self, titulo, detalles):
        detalles = [d for d in detalles if d]
        self.ctx["tema"] = {"titulo": titulo, "detalles": detalles} if detalles else None

    #seguimientos
    def es_eliptico(self, texto) -> bool:
        ultima = self.ctx["ultima_intencion"]
        if not ultima:
            return False
        t = texto_busqueda(texto)
        quitado = False
        hay_nombre = bool(self.kb.personajes(texto) or self.kb.cartas(texto))
        if hay_nombre and ultima not in USAN_NOMBRE:
            return False
        claves = list(self.kb._personajes) + list(self.kb._cartas)
        claves += ["unity cup", "unity", "aoharu hai", "aoharu cup", "aoharu", "ura finale", "ura finals",
                   "ura final", "ura", "primer escenario", "segundo escenario", "mlb", "ssr", "sr",
                   "f2p", "0lb", "1lb", "2lb", "3lb", "0 lb", "3 lb"]
        cats = self.categorias_seguimiento(ultima)
        claves += [s for s, i in self.kb._sinonimos if self.kb.know.loc[i, "category"] in cats]
        for c in sorted(set(claves), key=len, reverse=True):
            nuevo = re.sub(r"(?<= )" + re.escape(c) + r"(?= )", " ", t)
            if nuevo != t:
                quitado, t = True, nuevo
        resto = [w for w in t.split() if w not in RELLENO]
        return quitado and not resto

    def categorias_seguimiento(self, intencion) -> set:
        cats = set(self.kb.categorias(intencion))
        return cats | FILTROS_CARRERA if intencion in USAN_FILTROS else cats

    def intencion_eliptica(self, texto) -> str:
        ultima = self.ctx["ultima_intencion"]
        personajes, cartas = self.kb.personajes(texto), self.kb.cartas(texto)
        if ultima == "info_carta" and personajes and not cartas:
            return "info_personaje"
        if ultima in ("info_personaje", "distancia_pista_recomendada", "uma_facil_entrenar") and cartas and not personajes:
            return "info_carta"
        solo_escenario = (self.kb.escenario(texto) and not self.kb.personajes(texto) and not self.kb.cartas(texto)
                          and not self.kb.conocimiento(texto, self.kb.categorias(ultima)))
        if solo_escenario and ultima not in USAN_ESCENARIO:
            return "info_escenario"
        return ultima

    def ejecutar(self, intencion, texto, palabras_desconocidas=(), sugerencias=()):
        self.ctx["pendiente"] = None
        self._desconocidas = palabras_desconocidas
        self._sugerencias = list(sugerencias)
        self.redirigida = None  
        manejador = getattr(self, f"_h_{intencion}", None)
        if manejador is None:
            return self.kb.respuesta(intencion)
        if intencion in REDIRIGIBLES and self._mecanica_con_nombre(texto, intencion):
            self.redirigida = "info_escenario"  
            return self._h_info_escenario(texto)
        return manejador(texto)

    def _mecanica_con_nombre(self, texto, intencion) -> bool:
        filas = [f for f in self.kb.conocimiento(texto, {"mecanica_ura", "mecanica_unity"}) if f["name"][0].isupper()]
        if not filas:
            return False
        if intencion == "cartas_recomendadas":
            return not re.search(r" (mazo|deck|cartas|soporte|soportes|support) ", texto_busqueda(texto))
        return not self.kb.conocimiento(texto, self.kb.categorias(intencion))

    #utilidades de slots
    def _escenario(self, texto, usar_contexto=True):
        e = self.kb.escenario(texto) or (self.ctx["escenario"] if usar_contexto else None)
        if e:
            self.ctx["escenario"] = e
        return e

    def _personaje(self, texto, usar_contexto=True):
        ps = self.kb.personajes(texto)
        if ps:
            self.ctx["personaje"] = ps[0]
            return ps[0]
        return self.ctx["personaje"] if usar_contexto else None

    def _sugerir(self, intencion, texto):
        if not self._sugerencias or self.kb.personajes(texto) or self.kb.cartas(texto):
            return None
        sugerencia = self._sugerencias[0]
        self.ctx["pendiente"] = {"intencion": intencion, "falta": "personaje", "sugerencia": sugerencia}
        return self.kb.respuesta("_sugerencia_nombre", sugerencia=sugerencia)

    def _pedir(self, intencion, falta, estado):
        self.ctx["pendiente"] = {"intencion": intencion, "falta": falta}
        return self.kb.respuesta(estado)

    def _conocimiento(self, intencion, texto, titulo_general):
        filas = self.kb.conocimiento(texto, self.kb.categorias(intencion))
        todas = self.kb.know[self.kb.know["category"].isin(self.kb.categorias(intencion))]
        if len(filas) > 1:
            largos = [self.kb.evidencia_fila(texto, f) for f in filas]
            if max(largos) >= 12:
                filas = [f for f, n in zip(filas, largos) if n >= 0.6 * max(largos)]
        if filas:
            partes = [f"{f['name'][0].upper() + f['name'][1:]}: {frase(f['description'])} {frase(f['detail'])}"
                      for f in filas[:3]]
            elegidas = {f["name"] for f in filas[:3]}
            relacionadas = [r["name"] for _, r in todas.iterrows() if r["name"] not in elegidas]
            self._tema(lista(f["name"] for f in filas[:3]), [
                f"Relacionado con esto también puedo explicarte: {lista(relacionadas)}." if relacionadas else ""])
            return " ".join(partes)
        self._tema(titulo_general, [
            " ".join(f"{r['name'][0].upper() + r['name'][1:]}: {r['description'].lower()}." for _, r in todas.iterrows())])
        return self.kb.respuesta(intencion)

    #manejadores simples
    def _h_saludo(self, texto):
        return self.kb.respuesta("saludo")

    def _h_despedida(self, texto):
        r = self.kb.respuesta("despedida")
        self.reiniciar()
        return r

    def _h_fuera_dominio(self, texto):
        return self.kb.respuesta("fuera_dominio")

    def _h_info_general_juego(self, texto):
        if self.kb.escenario(texto):
            self.redirigida = "info_escenario"  
            return self._h_info_escenario(texto)
        if self.kb.conocimiento(texto, {"juego"}):
            return self._conocimiento("info_general_juego", texto, "el juego")
        filas = self.kb.know[self.kb.know["category"] == "juego"]
        self._tema("el juego", [f"{r['description']}. {r['detail']}." for _, r in filas.iterrows()])
        return self.kb.respuesta("info_general_juego")

    def _limites_stats(self, texto):
        filas = [f for f in self.kb.conocimiento(texto, {"mecanica_ura", "mecanica_unity"})
                 if str(f["name"]).startswith("límite de stats")]
        e = self.kb.escenario(texto)
        cat = {"ura_finale": "mecanica_ura", "unity_cup": "mecanica_unity"}.get(e)
        if cat:
            filas = [f for f in filas if f["category"] == cat] or filas
        return filas

    def _h_stats_funcion(self, texto):
        limites = self._limites_stats(texto)
        if limites:
            self._tema("el tope de stats", [" ".join(frase(f["detail"]) for f in limites)])
            return " ".join(frase(f["description"]) for f in limites)
        if (re.search(r" (prioriz\w*|prioridad\w*|primero|importante) ", texto_busqueda(texto))
                and not self.kb.conocimiento(texto, {"stat"})):
            return self._conocimiento("stats_funcion", "stat más importante", "los stats")   
        return self._conocimiento("stats_funcion", texto, "los stats")

    def _h_cartas_soporte(self, texto):
        return self._conocimiento("cartas_soporte", texto, "las cartas de soporte")

    def _h_recompensas_items(self, texto):
        return self._conocimiento("recompensas_items", texto, "los objetos")

    def _h_herencias(self, texto):
        return self._conocimiento("herencias", texto, "las herencias")

    def _h_habilidades_comprar(self, texto):
        return self._conocimiento("habilidades_comprar", texto, "las habilidades")

    def _h_subir_nivel(self, texto):
        return self._conocimiento("subir_nivel", texto, "subir de nivel")

    def _h_entrenamiento_basico(self, texto):
        return self._conocimiento("entrenamiento_basico", texto, "el ciclo de entrenamiento")

    def _h_distancias_aptitudes(self, texto):
        t = texto_busqueda(texto)
        m = re.search(r" (?:letra|aptitud|grado|tener|tenga|tiene|una|con|en) ([sabcdefg]) ", t) or \
            re.search(r" ([sabcdefg]) en (?:turf|dirt|pasto|tierra|sprint|mile|milla|media|larga|front|pace|late|end) ", t)
        if m and m.group(1) in GRADOS:
            fila = self.kb.know[self.kb.know["name"] == "aptitud"].iloc[0]
            self._tema("las aptitudes", [fila["detail"]])
            return f"{GRADOS[m.group(1)]}. {frase(fila['description'])}"
        return self._conocimiento("distancias_aptitudes", texto, "distancias, pistas y estilos")

    #escenarios
    def _h_mejor_escenario(self, texto):
        t = texto_busqueda(texto)
        general = [f for f in self.kb.conocimiento(texto, {"escenario"}) if f["name"] == "qué es un escenario"]
        if not ELEGIR_ESCENARIO.search(t) and (general or self.kb.escenario(texto)):
            self.redirigida = "info_escenario"   
            return self._h_info_escenario(texto)
        self._escenario(texto, usar_contexto=False)
        comparacion = [f for f in self.kb.conocimiento(texto, {"comparacion"})
                       if f["name"] == "diferencias entre escenarios"]
        if comparacion:
            f = comparacion[0]
            self._tema("las diferencias entre escenarios", [frase(f["detail"])])
            return frase(f["description"])
        filas = self.kb.know[(self.kb.know["category"] == "escenario") &
                             (self.kb.know["name"].isin(["URA Finale", "Unity Cup"]))]
        self._tema("los escenarios", [f"{r['name']}: {r['detail']}" for _, r in filas.iterrows()])
        return self.kb.respuesta("mejor_escenario")

    def _h_info_escenario(self, texto):
        mecanicas = self.kb.conocimiento(texto, {"mecanica_ura", "mecanica_unity"})
        general = [f for f in self.kb.conocimiento(texto, {"escenario"}) if f["name"] == "qué es un escenario"]
        if general and not mecanicas and not self.kb.escenario(texto):
            f = general[0]
            self._tema("los escenarios", [frase(f["detail"])])
            return f"{frase(f['description'])} {frase(f['detail'])}"
        comunes = self.kb.conocimiento(texto, {"entrenamiento"})
        if comunes and not mecanicas: 
            e = self._escenario(texto, usar_contexto=False)
            partes = " ".join(f"{f['name'][0].upper() + f['name'][1:]}: {frase(f['description'])} {frase(f['detail'])}"
                              for f in comunes[:2])
            if e:
                return f"En {NOMBRE_ESCENARIO[e]} funciona igual que en el otro escenario. {partes}"
            return partes
        e = self._escenario(texto)
        cat = {"ura_finale": "mecanica_ura", "unity_cup": "mecanica_unity"}
        if mecanicas:
            if e:
                propias = [f for f in mecanicas if f["category"] == cat[e]]
                mecanicas = propias or mecanicas
            partes, escenarios = [], []
            for f in mecanicas[:2]:
                esc = "ura_finale" if f["category"] == "mecanica_ura" else "unity_cup"
                escenarios.append(NOMBRE_ESCENARIO[esc])
                partes.append(f"{f['name']}: {frase(f['description'])} {frase(f['detail'])}")
            if len(set(escenarios)) == 1:
                self.ctx["escenario"] = "ura_finale" if escenarios[0] == "URA Finale" else "unity_cup"
            esc_fila = self.kb.know[(self.kb.know["category"] == "escenario") &
                                    (self.kb.know["name"] == escenarios[0])].iloc[0]
            self._tema(escenarios[0], [esc_fila["detail"]])
            return self.kb.respuesta("info_escenario", escenario=" y ".join(dict.fromkeys(escenarios)),
                                     texto=" ".join(partes))
        if not e:
            return self._pedir("info_escenario", "escenario", "_aclarar_escenario")
        fila = self.kb.know[(self.kb.know["category"] == "escenario") &
                            (self.kb.know["name"] == NOMBRE_ESCENARIO[e])].iloc[0]
        nombres_mec = self.kb.know[self.kb.know["category"] == cat[e]]["name"].tolist()
        self._tema(NOMBRE_ESCENARIO[e], [fila["detail"], f"Puedes preguntarme por: {lista(nombres_mec)}."])
        return self.kb.respuesta("info_escenario", escenario=NOMBRE_ESCENARIO[e], texto=fila["description"])

    #personajes
    def _h_info_personaje(self, texto):
        sugerencia = self._sugerir("info_personaje", texto)
        if sugerencia:
            return sugerencia
        t = texto_busqueda(texto)
        if re.search(r" (carta|cartas|support|soporte) ", t) and self.kb.personajes(texto) and not self.kb.cartas(texto):
            nombre = self.kb.personajes(texto)[0]  
            suyas = [c for c in self.kb.cards["card"] if c.split(" (")[0] == nombre]
            m = re.search(r"\(([^)]+)\)", texto)
            detalle = (f"Las cartas de {nombre} que conozco son: {lista(suyas)}." if suyas
                       else f"De hecho, aún no tengo ninguna carta de {nombre}.")
            return self.kb.respuesta("_carta_desconocida", carta=f"esa carta de {nombre}", detalle=detalle)
        if not self.kb.personajes(texto):
            propias = [f for f in self.kb.conocimiento(texto, {"mecanica_ura", "mecanica_unity", "modo"})
                       if f["name"][0].isupper()]
            if propias:   
                f = propias[0]
                self.redirigida = "info_escenario" if f["category"].startswith("mecanica") else "modos_juego"
                self._tema(f["name"], [frase(f["detail"])])
                return f"{f['name']}: {frase(f['description'])} {frase(f['detail'])}"
        if not self.kb.personajes(texto) and self.kb.cartas(texto):
            self.redirigida = "info_carta" 
            return self._h_info_carta(texto)
        nombre = self._personaje(texto, usar_contexto=not self._desconocidas)
        if not nombre:
            cartas = self.kb.cartas(texto)
            if cartas:
                return self._h_info_carta(texto)
            hallados = self.kb.buscar_descripcion(texto)
            if len(hallados) == 1:
                return self._h_info_personaje(hallados[0][0])
            if hallados:
                self._tema("los personajes encontrados", [" ".join(f for _, f in hallados)])
                return self.kb.respuesta("_busqueda_descripcion", lista=lista(n for n, _ in hallados))
            if self._desconocidas:
                ejemplos = lista(self.kb.rng.sample(list(self.kb.chars["name"]), 3))
                return self.kb.respuesta("_personaje_desconocido", ejemplos=ejemplos)
            return self._pedir("info_personaje", "personaje", "_aclarar_personaje")
        r = self.kb.chars.loc[nombre]
        letras = ", ".join(f"{TRADUCCION[c].split(' (')[0]} {r[c]}" for c in
                           ["turf", "dirt", "sprint", "mile", "medium", "long", "front", "pace", "late", "end"])
        self._tema(nombre, [f"Todas sus letras de aptitud: {letras}."])
        return self.kb.respuesta("info_personaje", **self.kb.ficha(nombre))

    def _h_distancia_pista_recomendada(self, texto):
        sugerencia = self._sugerir("distancia_pista_recomendada", texto)
        if sugerencia:
            return sugerencia
        nombre = self._personaje(texto)
        if not nombre:
            if re.search(r" (mi|esta|esa) (uma|personaje|corredora) ", texto_busqueda(texto)):
                return self._pedir("distancia_pista_recomendada", "personaje", "_aclarar_personaje")
            self._tema("elegir pista y distancia", [
                "Si me dices qué personaje entrenas, reviso sus aptitudes y te digo exactamente dónde correr."])
            return self.kb.respuesta("distancia_pista_recomendada")
        f = self.kb.ficha(nombre)
        apt = self.kb.aptitudes(nombre)
        texto_r = self.kb.respuesta("_distancia_pista_personaje", **f)
        for grupo, cat in (("pistas", "pista"), ("distancias", "distancia"), ("estilos", "estilo")):
            if not apt[grupo]:
                mejor = apt[grupo + "_mejor"]
                texto_r += " " + self.kb.respuesta("_sin_aptitud_A", personaje=nombre, categoria=cat,
                                                   mejor=f"{TRADUCCION[mejor]} ({self.kb.chars.loc[nombre][mejor]})")
        self._tema(nombre, [f"Crecimiento: {f['crecimiento']}. Objetivos de stats: {f['objetivos']}."])
        return texto_r

    def _h_uma_facil_entrenar(self, texto):
        faciles = self.kb.principiantes()
        pregunta_por_ella = bool(re.match(r" (y )?(ella )?(es|sera|seria|esta) ", texto_busqueda(texto)))
        nombre = self._personaje(texto, usar_contexto=pregunta_por_ella)
        self._tema("umas para principiantes", [
            "Una uma es fácil cuando tiene aptitud A en la pista, distancia y estilo de sus carreras objetivo, "
            "así no necesitas stats perfectos para cumplirlas."])
        if nombre:
            clave = "_uma_facil_si" if nombre in faciles else "_uma_facil_no"
            return self.kb.respuesta(clave, personaje=nombre, lista_umas=lista(faciles))
        if not faciles:
            return self.kb.respuesta("_uma_facil_sin_datos")
        return self.kb.respuesta("uma_facil_entrenar", lista_umas=lista(faciles))

    #cartas
    @staticmethod
    def _bono_stat(valor):
        partes = []
        for p in str(valor).split("|"):
            if ":" in p:
                s, n = p.split(":")
                partes.append(f"+{n} {s.capitalize()}")
        return " y ".join(partes) or "ninguno"

    def _h_info_carta(self, texto):
        sugerencia = self._sugerir("info_carta", texto)
        if sugerencia:
            return sugerencia
        ids = self.kb.cartas(texto)
        if not ids and self.kb.personajes(texto):
            return self._h_info_personaje(texto)
        if not ids and self.ctx["carta"] and not self._desconocidas:
            ids = [self.ctx["carta"]]
        if not ids:
            return self._pedir("info_carta", "carta", "_aclarar_carta")
        rareza = self.kb.rareza(texto)
        if rareza and any(self.kb.cards.loc[i, "rarity"] == rareza for i in ids):
            ids = [i for i in ids if self.kb.cards.loc[i, "rarity"] == rareza]
        lb_pedido = self.kb.limite(texto) or None
        respuestas = []
        for cid in ids[:2]:
            c = self.kb.cards.loc[cid]
            ef, exacto = self.kb.efecto(cid, lb_pedido)
            if ef["limit_break"] is None:  
                respuestas.append(self.kb.respuesta("_carta_sin_efectos", carta=c["card"], rareza=c["rarity"],
                                                    stat=c["stat"]))
                continue
            aviso = "" if exacto or not lb_pedido else f"(No tengo datos de {lb_pedido}; te muestro {ef['limit_break']}.) "
            escenario = {"both": "ambos escenarios", "ura_finale": "URA Finale",
                         "unity_cup": "Unity Cup"}[c["scenario"]]
            habilidad = f"Da la habilidad {c['skill']}. " if isinstance(c["skill"], str) else ""
            respuestas.append(aviso + self.kb.respuesta(
                "info_carta", carta=c["card"], rareza=c["rarity"], stat=c["stat"], escenario=escenario,
                habilidad_txt=habilidad, lb=ef["limit_break"], nivel=int(ef["level"]),
                amistad=int(ef["friendship_bonus_pct"]), entrenamiento=int(ef["training_eff_pct"]),
                prioridad=int(ef["specialty_prio"]), race_bonus=int(ef["race_bonus_pct"]),
                amistad_inicial=int(ef["initial_friendship"]), bono_stat=self._bono_stat(ef["stat_bonus"]),
                nota=ef["note"]))
        self.ctx["carta"] = ids[0]
        otros = self.kb.effects[self.kb.effects["card_id"] == ids[0]]
        self._tema(self.kb.cards.loc[ids[0], "card"], [
            "Datos por límite: " + "; ".join(
                f"{r['limit_break']} (nivel {int(r['level'])}): {r['note']}" for _, r in otros.iterrows())])
        return " ".join(respuestas)

    def _criterio_no_encaja(self, nombre, pref) -> bool:
        col = {"distancia": pref.get("distancia"), "estilo": pref.get("estilo"), "pista": pref.get("pista")}
        fila = self.kb.chars.loc[nombre]
        return any(v and fila[v] not in ("A", "S") for v in col.values())

    def _h_cartas_recomendadas(self, texto):
        sugerencia = self._sugerir("cartas_recomendadas", texto)
        if sugerencia:
            return sugerencia
        t = texto_busqueda(texto)
        recursos = {f["name"] for f in self.kb.conocimiento(texto, {"recurso"})}
        if recursos & {"tiradas (scouts)", "cartas gratis", "boletos (tickets)"} and "por qué cartas tirar" not in recursos:
            self.redirigida = "monedas_gacha"     
            return self._h_monedas_gacha(texto)
        if (re.search(r" (uma|umas|personaje|personajes|corredora|corredoras) ", t)
                and not re.search(r" (carta|cartas|mazo|deck|soporte|soportes|support) ", t)):
            self.redirigida = "uma_recomendada"      
            return self._h_uma_recomendada(texto)
        principiante = self.kb.preferencia_principiante(texto)
        if REEMPLAZO.search(t) and not ((principiante or self.kb.preferencia_f2p(texto)) and not self.kb.cartas(texto)):
            return self._reemplazo(texto)
        cards = self.kb.cards.copy()
        e = self._escenario(texto)
        nombre = self._personaje(texto)
        f2p = self.kb.preferencia_f2p(texto) or principiante
        stat = self.kb.stat_de_carta(texto)
        rareza = self.kb.rareza(texto)
        pref = self.kb.preferencias_carrera(texto)
        filtros = []
        if e:
            cards = cards[cards["scenario"].isin(["both", e])]
        if stat:
            cards = cards[cards["stat"] == stat]
            filtros.append(f"tipo {stat}")
        if rareza == "SSR" and (principiante or f2p):
            rareza = None  
        if rareza:
            cards = cards[cards["rarity"] == rareza] if (cards["rarity"] == rareza).any() else cards
            filtros.append(f"rareza {rareza}")
        distancias, estilos, pistas = set(), set(), {"turf"}
        if nombre and not self.kb.personajes(texto) and self._criterio_no_encaja(nombre, pref):
            nombre = None  
        if nombre:
            apt = self.kb.aptitudes(nombre)
            distancias, estilos = set(apt["distancias"]), set(apt["estilos"])
            pistas = set(apt["pistas"]) or {apt["pistas_mejor"]}
            filtros.append(f"{nombre} ({lista(TRADUCCION[d] for d in distancias) if distancias else 'sus distancias'})")
        if "distancia" in pref:
            distancias = {pref["distancia"]}
            filtros.append(TRADUCCION[pref["distancia"]])
        if "estilo" in pref:
            estilos = {pref["estilo"]}
            filtros.append(TRADUCCION[pref["estilo"]])
        if "pista" in pref:
            pistas = {pref["pista"]}
            filtros.append(TRADUCCION[pref["pista"]])
        if principiante:
            faciles = cards[(cards["facil_conseguir"] == 1) | (cards["f2p"] == 1) | (cards["inicial"] == 1)]
            cards = faciles if len(faciles) >= 3 else cards
        elif f2p:
            filtros.append("sin depender de SSR (F2P)")

        def puntaje(c):
            p = 0.0
            ef, _ = self.kb.efecto(c["card_id"])
            p += (ef["training_eff_pct"] + ef["friendship_bonus_pct"] + ef["race_bonus_pct"]) / 20
            if f2p:
                p += 4 if c["f2p"] == 1 else 0
                p -= 4 if c["rarity"] == "SSR" and c["f2p"] != 1 else 0
            else:
                p += NIVEL_RAREZA[c["rarity"]]
            for col, deseadas in (("distance", distancias), ("style", estilos)):
                valores = set(str(c[col]).split("|"))
                if "any" in valores:
                    p += 1
                elif deseadas and valores & deseadas:
                    p += 2.5
                elif deseadas:
                    p -= 3
            if c["track"] == "dirt":
                p += 2.5 if "dirt" in pistas else -5
            if e and c["scenario"] == e:
                p += 1
            return p

        if nombre:
            cards = cards[cards["card"].str.split(" (", regex=False).str[0] != nombre]
        if cards.empty:
            cards = self.kb.cards.copy()
        cards = cards.assign(_p=cards.apply(puntaje, axis=1)).sort_values("_p", ascending=False)
        elegidas, pals = [], 0
        for _, c in cards.iterrows():
            if c["stat"] == "Pal":
                if pals:
                    continue
                pals += 1
            elegidas.append(c)
            if len(elegidas) == 6:
                break
        nombres = [f"{c['card']} [{c['rarity']} {c['stat']}]" for c in elegidas]
        esc_txt = NOMBRE_ESCENARIO.get(e, "cualquiera de los dos escenarios")
        clave = "_mazo_principiante" if principiante else "cartas_recomendadas"
        r = self.kb.respuesta(clave, escenario=esc_txt, lista_cartas=lista(nombres))
        razones = self._razones_mazo(elegidas, distancias, estilos, e)
        self.ctx["mazo"] = {"cartas": [c["card_id"] for c in elegidas], "nombre": nombre, "escenario": e,
                            "distancias": distancias, "estilos": estilos, "razones": razones}
        tirar = [f for f in self.kb.conocimiento(texto, {"recurso"}) if f["name"] == "por qué cartas tirar"]
        if tirar:   
            r = frase(tirar[0]["description"]) + " " + r
        if filtros:
            r += f" (Filtré por: {lista(filtros)}.)"
        r += f" Por qué: {razones}"
        self._tema("las cartas recomendadas", [
            " ".join(f"{c['card'].split(' (')[0]}: {self.kb.efecto(c['card_id'])[0]['note']}" for c in elegidas)])
        return r

    @staticmethod
    def _corto(card):
        return card.split(" (")[0]

    def _razones_mazo(self, elegidas, distancias, estilos, e) -> str:
        razones, speed_dicho = [], False
        for c in elegidas:
            partes = []
            if c["stat"] == "Pal":
                partes.append("carta amiga (Pal) que ayuda con energía y eventos")
            elif c["stat"] == "Speed" and not speed_dicho:
                partes.append("Speed, el stat más importante")
                speed_dicho = True
            else:
                partes.append(f"sube {c['stat']}")
            dist = set(str(c["distance"]).split("|")) - {"any"}
            est = set(str(c["style"]).split("|")) - {"any"}
            if dist & set(distancias or ()):
                partes.append("encaja con " + lista(TRADUCCION[d] for d in dist & set(distancias)))
            elif est & set(estilos or ()):
                partes.append("ideal para " + lista(TRADUCCION[s] for s in est & set(estilos)))
            elif e and c["scenario"] == e:
                partes.append(f"pensada para {NOMBRE_ESCENARIO[e]}")
            if c["f2p"] == 1 or c["facil_conseguir"] == 1 or c["rarity"] != "SSR":
                partes.append("fácil de conseguir")
            ef, _ = self.kb.efecto(c["card_id"])
            if ef["training_eff_pct"] >= 10:
                partes.append(f"eficiencia de entrenamiento {int(ef['training_eff_pct'])}%")
            elif ef["race_bonus_pct"] >= 10:
                partes.append(f"bono de carrera {int(ef['race_bonus_pct'])}%")
            elif ef["friendship_bonus_pct"]:
                partes.append(f"bono de amistad {int(ef['friendship_bonus_pct'])}%")
            razones.append(f"{self._corto(c['card'])} ({', '.join(partes[:3])})")
        return "; ".join(razones) + "."

    def _alternativas(self, card_id, excluir, n=2):
        base = self.kb.cards.loc[card_id]
        mazo = self.ctx["mazo"] or {}
        cand = self.kb.cards[(self.kb.cards["stat"] == base["stat"]) & (~self.kb.cards.index.isin(excluir))
                             & (self.kb.cards.index != card_id)]
        cand = cand[(cand["rarity"] != "SSR") | (cand["f2p"] == 1) | (cand["facil_conseguir"] == 1)]
        e = mazo.get("escenario") or self.ctx["escenario"]
        if e:
            cand = cand[cand["scenario"].isin(["both", e])]
        if mazo.get("nombre"):
            cand = cand[cand["card"].str.split(" (", regex=False).str[0] != mazo["nombre"]]
        distancias, estilos = set(mazo.get("distancias") or ()), set(mazo.get("estilos") or ())

        def puntos(c):
            p = 2 if (c["f2p"] == 1 or c["facil_conseguir"] == 1) else 0
            if set(str(c["distance"]).split("|")) & distancias:
                p += 1
            if set(str(c["style"]).split("|")) & estilos:
                p += 1
            ef, _ = self.kb.efecto(c.name)
            return p + (ef["training_eff_pct"] + ef["friendship_bonus_pct"]) / 20
        if cand.empty:
            return []
        return [cid for cid in cand.assign(_p=cand.apply(puntos, axis=1)).sort_values("_p", ascending=False).index[:n]]

    def _reemplazo(self, texto):
        mazo = self.ctx["mazo"] or {}
        en_mazo = mazo.get("cartas", [])
        objetivos = self.kb.cartas(texto)
        t = texto_busqueda(texto)
        if not objetivos and self.ctx["carta"] and re.search(r" (la|lo|esa|ese|esta|este|eso) ", t):
            objetivos = [self.ctx["carta"]]
        if objetivos:
            partes = []
            for cid in objetivos[:2]:
                alt = self._alternativas(cid, en_mazo)
                c = self.kb.cards.loc[cid]
                if alt:
                    partes.append(self.kb.respuesta(
                        "_reemplazo", carta=self._corto(c["card"]), stat=c["stat"],
                        alternativas=lista(f"{self.kb.cards.loc[a, 'card']} [{self.kb.cards.loc[a, 'rarity']}]"
                                           for a in alt)))
            self.ctx["carta"] = objetivos[0]
            if partes:
                return " ".join(partes)
        if en_mazo:
            cambios, usadas = [], list(en_mazo)
            for cid in en_mazo:
                c = self.kb.cards.loc[cid]
                if c["rarity"] == "SSR" and c["f2p"] != 1 and c["facil_conseguir"] != 1:
                    alt = self._alternativas(cid, usadas, n=1)  
                    if alt:
                        usadas.append(alt[0])
                        cambios.append(f"{self._corto(c['card'])} → {self.kb.cards.loc[alt[0], 'card']}")
            if cambios:
                return self.kb.respuesta("_reemplazo_mazo", cambios="; ".join(cambios))
        return self.kb.respuesta("_reemplazo_sin_mazo")

    def _calendario(self, texto, nombre):
        anio = self.kb.anio(texto)
        distancias = pistas = None
        filtro = ""
        pref = self.kb.preferencias_carrera(texto)
        if "distancia" in pref or "pista" in pref:
            distancias = [pref["distancia"]] if "distancia" in pref else None
            pistas = [pref["pista"]] if "pista" in pref else None
            criterio = lista(TRADUCCION[v] for v in (distancias or []) + (pistas or []))
            filtro = f" para {nombre} en {criterio}" if nombre and self.kb.personajes(texto) else " para " + criterio
            nombre = None
        if nombre:
            apt = self.kb.aptitudes(nombre)
            distancias = apt["distancias"] or [apt["distancias_mejor"]]
            pistas = apt["pistas"] or [apt["pistas_mejor"]]
            filtro = f" para {nombre} (aptitud A en {lista(TRADUCCION[d] for d in distancias)})"

        def fmt(df):
            return lista(f"{r['carrera']} ({r['mes']}, {int(r['distancia_m'])} m{' tierra' if r['pista'] == 'dirt' else ''})"
                         for _, r in df.iterrows()) if len(df) else "ninguna G1 encaja"
        if anio:
            g1 = self.kb.carreras_g1(anio, distancias, pistas)
            texto_r = self.kb.respuesta("_calendario", titulo=f"del año {anio}{filtro}", lista_carreras=fmt(g1))
        else:
            partes = [f"{a}: {fmt(self.kb.carreras_g1(a, distancias, pistas))}" for a in self.kb.ANIOS]
            texto_r = self.kb.respuesta("_calendario", titulo=f"por año{filtro}", lista_carreras="; ".join(partes))
        if self._escenario(texto, usar_contexto=False) == "unity_cup":
            fila = self.kb.know[self.kb.know["name"] == "carreras de equipo"].iloc[0]
            texto_r += " En Unity Cup recuerda las carreras de equipo: " + frase(fila["detail"][0].lower() + fila["detail"][1:])
        texto_r += " Recuerda no correr más de 2 carreras seguidas."
        return texto_r

    def _h_planificar_carreras(self, texto):
        nombre = self._personaje(texto, usar_contexto=False)
        t = texto_busqueda(texto)
        if self.kb.anio(texto) or re.search(r" (calendario|calendarios|g1|cronograma|planificacion) ", t):
            nombre = nombre or self.ctx["personaje"]
            return self._calendario(texto, nombre)
        pide_carreras = re.search(r" (que|cuales) carreras | carreras (me |le )?(recomiendas|recomiendes|debo|tengo|"
                                  r"puedo|conviene|convienen|hago|corro|correr)| por ano | cada ano | todos los anos |"
                                  r" todas las carreras ", t.replace("ñ", "n"))
        uma = nombre or self.ctx["personaje"]
        if pide_carreras and uma:
            return self._calendario(texto, uma)
        respuesta = self._conocimiento("planificar_carreras", texto, "las carreras")
        if nombre:
            f = self.kb.ficha(nombre)
            respuesta = (f"Para {nombre}, elige carreras en pista {f['pistas']} y distancia {f['distancias']}. "
                         + respuesta)
        return respuesta

    def _h_uma_recomendada(self, texto):
        pref = self.kb.preferencias_carrera(texto)
        distancias = [pref["distancia"]] if "distancia" in pref else []
        pistas = [pref["pista"]] if "pista" in pref else []
        estilos = [pref["estilo"]] if "estilo" in pref else []
        metros = re.search(r" (\d{4}) ?(?:m|metros|mts) ", texto_busqueda(texto))
        if metros and not distancias:
            m = int(metros.group(1))
            distancias = ["sprint" if m <= 1400 else "mile" if m <= 1800 else "medium" if m <= 2400 else "long"]
        carreras = self.kb.carreras_mencionadas(texto)
        if carreras:
            r = self.kb.races.set_index("race_id").loc[carreras[0]]
            distancias, pistas = distancias or [r["categoria"]], pistas or [r["pista"]]
        if not (distancias or pistas or estilos):
            if (self.kb.personajes(texto) or self._sugerencias
                    or re.search(r" quien (es|era|fue) ", texto_busqueda(texto))):
                self.redirigida = "info_personaje"
                return self._h_info_personaje(texto)
            return self.kb.respuesta("uma_recomendada")
        umas, cumplen = self.kb.umas_para(distancias, pistas, estilos)
        columnas = distancias + pistas + estilos

        def etiqueta(n):
            fila = self.kb.chars.loc[n]
            letras = ", ".join(TRADUCCION[c].split(" (")[0] + " " + fila[c] for c in columnas)
            return f"{n} ({letras})"
        criterio = lista(TRADUCCION[c] for c in columnas)
        if carreras:
            criterio += f" (como {self.kb.races.set_index('race_id').loc[carreras[0], 'carrera']})"
        clave = "_uma_recomendada_lista" if cumplen else "_uma_recomendada_vacia"
        self._tema("umas recomendadas", [
            "Para entrenarla más fácil, revisa también que sus carreras objetivo encajen con esas aptitudes y usa "
            "cartas del stat clave de esa distancia."])
        return self.kb.respuesta(clave, criterio=criterio, lista_umas=lista(etiqueta(n) for n in umas))

    def _h_monedas_gacha(self, texto):
        respuesta = self._conocimiento("monedas_gacha", texto, "las monedas y tiradas")
        nombres = {f["name"] for f in self.kb.conocimiento(texto, {"recurso"})}
        if "por qué cartas tirar" in nombres:
            ssr = self.kb.cards[(self.kb.cards["rarity"] == "SSR") & (self.kb.cards["stat"] != "Pal")].copy()
            ssr["_p"] = ssr["card_id"].map(lambda c: self.kb.efecto(c)[0]["training_eff_pct"]
                                          + self.kb.efecto(c)[0]["friendship_bonus_pct"])
            top = ssr.sort_values("_p", ascending=False).head(5)
            respuesta += " Según mi base, las SSR más fuertes son: " + lista(
                f"{c['card']} [{c['stat']}]" for _, c in top.iterrows()) + "."
        if "recompensas iniciales" in nombres or "cartas gratis" in nombres:
            iniciales = self.kb.cards[self.kb.cards["inicial"] == 1]
            if len(iniciales):
                respuesta += " Cartas iniciales registradas en la base: " + lista(iniciales["card"]) + "."
        return respuesta

    def _h_modos_juego(self, texto):
        return self._conocimiento("modos_juego", texto, "los modos de juego")

    #seguimiento
    def _h_pedir_mas_detalle(self, texto):
        tema = self.ctx["tema"]
        if not tema and self.kb.escenario(texto):
            self.redirigida = "info_escenario"   
            return self._h_info_escenario(texto)
        if not tema:
            return self.kb.respuesta("_fallback")
        if not tema["detalles"]:
            return self.kb.respuesta("_sin_mas_detalle", tema=tema["titulo"])
        detalle = tema["detalles"].pop(0)
        return self.kb.respuesta("pedir_mas_detalle", tema=tema["titulo"]) + detalle
