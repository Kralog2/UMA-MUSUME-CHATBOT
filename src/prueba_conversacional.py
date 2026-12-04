"""
Evaluación conversacional (sección 3.7): ejecuta conversaciones guionizadas y
documenta el resultado en results/pruebas_conversacionales.md.
Uso:  python -m src.prueba_conversacional
"""
import warnings
from pathlib import Path
import pandas as pd
warnings.filterwarnings("ignore")
from src.chatbot import Chatbot
RAIZ = Path(__file__).resolve().parents[1]
PRUEBAS = {
    "1. Diferentes expresiones para una misma intención": [
        [("explicame el modo unity cup", {"info_escenario"}, "Unity Cup", None)],
        [("de que se trata ura finale", {"info_escenario"}, "URA Finale", None)],
        [("como va eso del aoharu", {"info_escenario"}, "Unity Cup", None)],
        [("para que me sirve la stamina", {"stats_funcion"}, "Stamina", None)],
        [("que efecto tiene el power en carrera", {"stats_funcion"}, "Power", None)],
        [("la velocidad para que es", {"stats_funcion"}, "Speed", None)],
        [("platicame de Agnes Tachyon", {"info_personaje"}, "Agnes Tachyon", None)],
        [("y esa Curren Chan quien es", {"info_personaje"}, "Curren Chan", None)],
        [("datos de Seiun Sky porfa", {"info_personaje"}, "Seiun Sky", None)],
    ],
    "2. Mensajes que no aparecen en el dataset": [
        [("me conviene descansar si tengo 25 de fallo", {"entrenamiento_basico"}, None, None)],
        [("que carta de stamina me sirve para Super Creek en aoharu", {"cartas_recomendadas"}, "Stamina", None)],
        [("cual es la diferencia entre un spirit burst normal y uno extremo", {"info_escenario"}, "Spirit Burst", None)],
        [("soy nuevo, que uma agarro primero", {"uma_facil_entrenar"}, None, None)],
        [("que gano si le gano a happy meek", {"info_escenario"}, "Happy Meek", None)],
        [("para que quiero tantos zapatos", {"recompensas_items"}, None, None)],
    ],
    "3. Conversaciones de al menos tres turnos relacionados": [
        [("¿quién es Silence Suzuka?", {"info_personaje"}, "Silence Suzuka", None),
         ("¿en qué distancia le conviene correr?", {"distancia_pista_recomendada"}, "Silence Suzuka", None),
         ("¿y qué cartas le recomiendas para unity cup?", {"cartas_recomendadas"}, "Silence Suzuka", None),
         ("¿y en URA?", {"cartas_recomendadas"}, "URA Finale", None)],
        [("¿cómo funciona Unity Cup?", {"info_escenario"}, "Unity Cup", None),
         ("¿y cuál es el límite de stats?", {"info_escenario"}, "1300", None),
         ("¿y en URA Finale?", {"info_escenario"}, "URA Finale", None),
         ("dame más detalle", {"pedir_mas_detalle"}, "URA Finale", None)],
        [("¿qué bonos da la carta de Fine Motion?", {"info_carta"}, "Fine Motion", None),
         ("¿y a 0lb?", {"info_carta"}, "0LB", None),
         ("¿y la de Vodka?", {"info_carta"}, "Vodka", None)],
    ],
    "4. Tratamiento de preguntas ambiguas": [
        [("Kitasan Black", {"_uma_o_carta"}, None, None),
         ("la uma", {"info_personaje"}, "Kitasan Black", None)],
        [("¿cómo funciona el escenario?", {"info_escenario"}, "?", "Te explico"),
         ("el primero", {"info_escenario"}, "Primer escenario", None)],
        [("¿qué stats necesita para sus objetivos?", {"info_personaje"}, None, "Speed 1500"),
         ("Oguri Cap", {"info_personaje"}, "Oguri Cap", None)],
        [("¿en qué pista debería correr mi uma?", {"distancia_pista_recomendada"}, None, None),
         ("Haru Urara", {"distancia_pista_recomendada"}, "tierra", None)],
    ],
    "5. Manejo de consultas fuera del dominio": [
        [("¿quién ganó el mundial de 2022?", {"fuera_dominio", "_desconocido"}, None, None)],
        [("dame una receta de enchiladas", {"fuera_dominio", "_desconocido"}, None, None)],
        [("xyzzy plugh", {"fuera_dominio", "_desconocido"}, None, None)],
        [("que celular me compro", {"fuera_dominio", "_desconocido"}, None, None)],
    ],
    "6. Reinicio del contexto conversacional": [
        [("¿quién es Gold Ship?", {"info_personaje"}, "Gold Ship", None),
         ("reiniciar", {"_reinicio"}, None, None),
         ("¿qué stats necesita para sus objetivos?", {"info_personaje"}, None, "Gold Ship"),
         ("dame más detalle", {"pedir_mas_detalle"}, None, "Gold Ship")],
        [("¿qué cartas uso en Unity Cup?", {"cartas_recomendadas"}, "Unity Cup", None),
         ("/reiniciar", {"_reinicio"}, None, None),
         ("¿y Gold Ship?", {"info_personaje", "_uma_o_carta"}, None, "Unity Cup")],
    ],
    "7. Regresión: chat de prueba del usuario (24/11/2026)": [
        [("dame un mazo para silence suzuka", {"cartas_recomendadas"}, "Silence Suzuka", None),
         ("de marunsenky", {"cartas_recomendadas"}, "Maruzensky", None),
         ("cartas", {"cartas_recomendadas"}, "Maruzensky", None),
         ("dame uno mazo para marunzensky", {"cartas_recomendadas"}, "Maruzensky", "Filtré por: Silence Suzuka"),
         ("dame uno mazo para maruzenky", {"cartas_recomendadas"}, "Maruzensky", "Filtré por: Silence Suzuka"),
         ("dame uno mazo para maruzensky", {"cartas_recomendadas"}, "Maruzensky", None),
         ("qye duferencias tiene", {"_desconocido", "_ambiguo", "mejor_escenario", "pedir_mas_detalle"}, None, None),
         ("que diferencias tienen los escenarios", {"mejor_escenario"}, "1400", None),
         ("que es la Unity cup", {"info_escenario"}, "Unity Cup", None),
         ("cuales son son caracteristicas", {"pedir_mas_detalle"}, "Unity Cup", None),
         ("que diferencia tiene con el otro escenario", {"mejor_escenario"}, "URA Finale", None),
         ("cuantas carreras puedo correr antes de descansar", {"planificar_carreras"}, "2 carreras seguidas", None),
         ("que carreras extras me recomiendas hacer", {"planificar_carreras"}, "G1", None),
         ("que carreras puedo hacer", {"planificar_carreras"}, None, None),
         ("que son los fans", {"planificar_carreras", "info_general_juego"}, "fans", None),
         ("para que sirven los fans", {"planificar_carreras", "info_general_juego"}, "fans", None),
         ("como entreno a una uma?", {"entrenamiento_basico"}, None, None),
         ("como entreno a una uma", {"entrenamiento_basico"}, None, None),
         ("como entreno", {"entrenamiento_basico"}, None, None),
         ("que es el animo", {"entrenamiento_basico"}, "Ánimo", None),
         ("cual es el maximo de los stats", {"stats_funcion", "info_escenario"}, "1400", None),
         ("cual es el rango maximo", {"info_general_juego"}, "SS", None),
         ("cual es el rango maximo de las habilidades", {"habilidades_comprar"}, "doradas", None),
         ("que habilidades me recomiendas para front", {"habilidades_comprar"}, "Front Runner Savvy", None),
         ("habilidades para front", {"habilidades_comprar"}, "Front Runner Savvy", None),
         ("cual es el rango maximo de las aptitudes", {"distancias_aptitudes"}, "S (mejor)", None)],
    ],
    "8. Nombres y términos mal escritos": [
        [("quien es silense suzuka", {"info_personaje"}, "Silence Suzuka", None)],
        [("info de golship", {"info_personaje"}, "Gold Ship", None)],
        [("hablame de kitasa black", {"info_personaje", "_uma_o_carta"}, "Kitasan Black", None)],
        [("quien es mcquin", {"info_personaje", "uma_recomendada"}, "Mejiro McQueen?", None),
         ("si", {"info_personaje"}, "Mejiro McQueen", None)],
        [("que es la enfermria", {"entrenamiento_basico"}, "Enfermería", None)],
        [("que es un spirit brust", {"info_escenario"}, "Spirit Burst", None)],
        [("para que sirve la stamna", {"stats_funcion"}, "Stamina", None)],
    ],
    "9. Regresión: segundo chat de prueba del usuario (26/11/2026)": [
        [("que es el juego?", {"info_general_juego"}, None, None),
         ("de que va el juego?", {"info_general_juego"}, None, None),
         ("como se juega?", {"info_general_juego"}, "mazo", None),
         ("que carreras me recomienddas correr antes del primer año?", {"planificar_carreras"}, "Hopeful", None),
         ("que carreras me recomiendas correr antes del año señior?", {"planificar_carreras"}, "Kikuka", None),
         ("que cartas me recomiendas para mi priimer mazo?", {"cartas_recomendadas"}, "fáciles de conseguir", None),
         ("si soy nuevo no tengo ssr", {"cartas_recomendadas"}, None, None),
         ("si soy nuevo no tengo las ssr que mencionas", {"cartas_recomendadas"}, None, "Filtré por: rareza SSR"),
         ("que son los carats?", {"monedas_gacha"}, "1,500", None),
         ("como consigo cartas?", {"monedas_gacha"}, "tiradas", None),
         ("como consigo carats", {"monedas_gacha"}, "inicio de sesión", None),
         ("por cuales cartas debería tirar cuando regresen", {"cartas_recomendadas", "monedas_gacha"}, "Prioriza tirar", None),
         ("que es el team trials?", {"modos_juego"}, "PvP", None),
         ("que debo de priorizar en los primeros turnos?", {"entrenamiento_basico"}, "vínculo", None),
         ("que debo priorizar en la unity cup?", {"info_escenario"}, "llamas", None),
         ("cuanto es el máximo del nivel de cartas?", {"subir_nivel"}, "50", None),
         ("como consigo los glitter?", {"monedas_gacha", "subir_nivel"}, "Dream Glimmer", None),
         ("que es el glimmer?", {"monedas_gacha", "subir_nivel"}, "potencial", None),
         ("para que sirven las herraduras?", {"monedas_gacha"}, "herraduras", None),
         ("como consigo herraduras plateadas, doradas y arcoiris?", {"monedas_gacha"}, "plateadas", None),
         ("como puedo competir con otras personas?", {"modos_juego"}, "Team Trials", None),
         ("donde puedo comprar cosas?", {"monedas_gacha"}, "tienda", None),
         ("como consigo monedas?", {"monedas_gacha"}, "monies", None),
         ("como consigo puntos de apoyo?", {"monedas_gacha"}, "cartas de soporte", None),
         ("como puedo curar las enfermedades?", {"entrenamiento_basico"}, "enfermería", None),
         ("se pueden enfermar las umas?", {"entrenamiento_basico"}, "enfermería", None),
         ("que me recomiendas de herencias?", {"herencias"}, "padres", None),
         ("cual es el recomendado de estrellas para herencias?", {"herencias"}, "9★", None),
         ("recomiendame un calendario para unity cup", {"planificar_carreras"}, "G1", None),
         ("como consigo las cartas gratis?", {"monedas_gacha"}, "gratis", None),
         ("que es la amitad?", {"cartas_soporte"}, "vínculo", None),
         ("que son los rangos?", {"info_general_juego"}, "SS", None),
         ("cuando me recomiendas usar las llamas?", {"info_escenario"}, "llamas", None),
         ("como consigo dinero?", {"monedas_gacha"}, "monies", None),
         ("para que sirven las carreras diarias?", {"modos_juego"}, "carats", None),
         ("para que sirven las carreras diarias legendarias?", {"modos_juego"}, "Star Pieces", None),
         ("que son los eventos?", {"info_general_juego", "modos_juego"}, "evento", None),
         ("para que sirven las estrellas de personajes?", {"subir_nivel"}, "habilidad única", None),
         ("hasta cuantas estrellas puede llegar un personje?", {"subir_nivel"}, "5★", None),
         ("como consigo estrellas de personajes?", {"subir_nivel"}, "Star Pieces", None),
         ("como mejoro el potencial de un personaje?", {"subir_nivel"}, "Dream Glimmer", None)],
    ],
    "10. Funciones nuevas: mazo de principiante, mejor uma, calendario y cartas iniciales": [
        [("cual uma me recomiendas para correr en tierra", {"uma_recomendada"}, "Haru Urara", None)],
        [("mejor uma escapista para milla", {"uma_recomendada"}, "Silence Suzuka", None)],
        [("que uma uso para el kikuka sho", {"uma_recomendada"}, "Larga", None)],
        [("que uma conviene para 3200 metros", {"uma_recomendada"}, "Larga", None)],
        [("armame un mazo para principiantes en unity cup", {"cartas_recomendadas"}, "fáciles de conseguir", None)],
        [("con que cartas empieza un jugador", {"monedas_gacha"}, "tutorial", None)],
        [("que carreras g1 hay en el segundo año", {"planificar_carreras"}, "Kikuka", None)],
        [("quien es gold ship", {"info_personaje"}, "Gold Ship", None),
         ("dame su calendario de carreras", {"planificar_carreras"}, "para Gold Ship", None)],
    ],
    "11. Regresión: tercer chat de prueba del usuario y respuestas a '¿quieres...?' (30/11/2026)": [
        [("que son las habilidaddes", {"habilidades_comprar"}, "Tipos de habilidad", None),
         ("cuales me recomiendas para front", {"habilidades_comprar"}, "front runner", None)],
        [("como puedo conseguir mas cartas", {"monedas_gacha"}, "tiradas", None)],
        [("quien es la especialita??", {"info_personaje"}, "Special Week", None)],
        [("quien es la protagonista??", {"info_personaje"}, "Special Week", None)],
        [("quien es tamamo cross", {"info_personaje"}, "no", None)],
        [("dame unmazo para oguri cap para mile", {"cartas_recomendadas"}, "Mile", None)],
        [("hablame de oguri cap", {"info_personaje"}, "Oguri Cap", None),
         ("dame un calendario para mile", {"planificar_carreras"}, "para Mile", "para Oguri"),
         ("las mejores cartas sr para sprint", {"cartas_recomendadas"}, "Filtré por: rareza SR y Sprint", "Oguri"),
         ("las mejores cartas para front", {"cartas_recomendadas"}, "Escapista", "Oguri"),
         ("tierra", {"cartas_recomendadas"}, "Filtré por", None)],
        [("que debo de priirizar", {"entrenamiento_basico"}, "Prioridades", None)],
        [("¿que stat dedo de priorizar?", {"stats_funcion"}, "más importante", None),
         ("cual es la mas importante", {"stats_funcion"}, "Speed", None)],
        [("donde consigo mas tickets??", {"monedas_gacha"}, "Boletos", None),
         ("para que sirven los tickets", {"monedas_gacha"}, "Boletos", None)],
        [("cuales son las mejores uma en tierra", {"uma_recomendada"}, "Haru Urara", None),
         ("las mejores para front", {"uma_recomendada"}, "Escapista", None)],
        [("como va eso del aoharu", {"info_escenario"}, "Unity Cup", None)],
        [("hola buenas", {"saludo"}, None, None),
         ("si", {"_oferta"}, None, "no estoy seguro"),
         ("que es el ura finale", {"info_escenario"}, "URA Finale", None)],
        [("asdf qwer", {"_desconocido"}, None, None),
         ("claro", {"_oferta"}, None, "no estoy seguro")],
        [("zxcv bnm", {"_desconocido"}, None, None),
         ("no gracias", {"_oferta"}, None, "no estoy seguro")],
        [("dame cartas para oguri", {"cartas_recomendadas"}, None, None),
         ("si soy nuevo", {"cartas_recomendadas"}, "fáciles de conseguir", None)],
    ],
    "12. Regresión: conversación del profesor, alguien que no conoce el juego (30/11/2026)": [
        [("De que va el juego", {"info_general_juego"}, None, None),
         ("Que es una uma?", {"info_general_juego"}, "chica caballo", None),
         ("Porque?", {"pedir_mas_detalle"}, None, "no estoy seguro"),
         ("Que es la relacion de peso y potencia }", {"stats_funcion"}, "peso no es un stat", None),
         ("Como se juega?", {"info_general_juego"}, "Elige una uma", None)],
        [("asdf qwer", {"_desconocido"}, None, None),
         ("¿por qué?", {"_porque_sin_contexto"}, None, None)],
        [("que son las umas", {"info_general_juego"}, "caballo", None)],
        [("explicame que son las uma musume", {"info_general_juego"}, "caballo", None)],
    ],
    "13. Regresión: cuarto chat, preguntas de jugador nuevo (01/12/2026)": [
        [("que son los escenarios", {"info_escenario"}, "versión del modo carrera", None),
         ("para que sirven", {"info_escenario"}, "Sirven para", "no estoy seguro")],
        [("armame un mazo", {"cartas_recomendadas"}, "Por qué:", None),
         ("porque estas cartas?", {"cartas_recomendadas"}, "Las elegí", None),
         ("armame un mazo para oguri cap", {"cartas_recomendadas"}, "Oguri Cap", None),
         ("si solo lo quisiera para ura final?", {"cartas_recomendadas"}, "URA Finale", None),
         ("y si ahora quisiera que fuese para maruzensky?", {"cartas_recomendadas"}, "Maruzensky", "carismática"),
         ("que cartas me recomiendas para cambiar lass que no tengo?", {"cartas_recomendadas"}, "→", None),
         ("si no tengo la carta de Biko Pegasus, por cual me recomiendas cambiarla?", {"cartas_recomendadas"},
          "Biko Pegasus", None),
         ("y si no la tengo?", {"cartas_recomendadas"}, "Biko Pegasus", None)],
        [("como se juega la unity cup?", {"info_escenario"}, "llama blanca", None),
         ("como jugar el escenario de unity cup", {"info_escenario"}, "Team Zenith", None),
         ("quien es riko kashimoto?", {"info_escenario"}, "directora interina", None),
         ("que hace riko en unity cup?", {"info_escenario"}, "Riko", "Cartas recomendadas"),
         ("que son los enfrentamientos de la unity cup?", {"info_escenario"}, "5 carreras", None),
         ("que es el team zenith?", {"info_escenario"}, "Bitter Glasse", None),
         ("que es el espiritu?", {"info_escenario"}, "Spirit Burst", None)],
        [("que son las team trials?", {"modos_juego"}, "Team Trials", None),
         ("para que me sirve?", {"modos_juego"}, "Friend Points", None)],
        [("que son las chispas", {"herencias"}, "Estrellas de herencia", None),
         ("que son las sparks?", {"herencias"}, "Estrellas de herencia", None),
         ("que es un legado", {"herencias"}, "legado", None),
         ("cuantas sparks debo tener?", {"herencias"}, "1★ a 3★", None)],
        [("que es el campamento dde vereano?", {"entrenamiento_basico"}, "dos escenarios", None),
         ("y en unity cup?", {"info_escenario"}, "funciona igual", None)],
        [("que es el campamento de verano en unity cup?", {"info_escenario", "entrenamiento_basico"}, "nivel 5",
          "Te explico URA")],
        [("cual es el nivel maximo de la habilidad del personaje?", {"subir_nivel"}, "nivel 6", "cartas")],
        [("que son las condiciones positivas?", {"entrenamiento_basico"}, "Charming", None)],
        [("hablame de maruzensky", {"info_personaje"}, "Maruzensky", None),
         ("que carreras me recomiendas correr antes del primer año?", {"planificar_carreras"}, "Junior", None),
         ("y para el segundo?", {"planificar_carreras"}, "Classic", "no estoy seguro"),
         ("que carreras me recomiendas correr por año para marusensky?", {"planificar_carreras"}, "Senior:", None),
         ("que carreras me recomiendas correr?", {"planificar_carreras"}, "Junior:", None)],
        [("la carta Maruzensky (Sentimental Flare ♪) que hace?", {"info_carta", "info_personaje"}, "Maruzensky",
          "carismática")],
        [("hablame de maruzensky", {"info_personaje"}, "Maruzensky", None),
         ("hablame de sweep tosho", {"info_carta"}, "Sweep Tosho", "carismática")],
        [("me puedes ayudar?", {"saludo"}, None, None),
         ("si", {"_oferta"}, None, None),
         ("dime ejemplos", {"_ejemplos"}, "?", None)],
    ],
}


def mensajes():
    return [t[0] for convs in PRUEBAS.values() for conv in convs for t in conv]


def verificar_no_en_dataset():
    usados = set(pd.read_csv(RAIZ / "data/train.csv")["texto"].str.lower()) | \
             set(pd.read_csv(RAIZ / "data/test.csv")["texto"].str.lower())
    return [m for m in mensajes() if m.lower() in usados]


def ejecutar(bot=None):
    bot = bot or Chatbot(semilla=7)
    resultados = []
    for seccion, conversaciones in PRUEBAS.items():
        for n, conv in enumerate(conversaciones, 1):
            bot.reiniciar()
            for mensaje, aceptadas, contiene, no_contiene in conv:
                r = bot.responder(mensaje)
                ok = r.intencion in aceptadas
                ok &= contiene is None or contiene.lower() in r.texto.lower()
                ok &= no_contiene is None or no_contiene.lower() not in r.texto.lower()
                resultados.append({"seccion": seccion, "conversacion": n, "mensaje": mensaje,
                                   "esperado": "/".join(sorted(aceptadas)), "intencion": r.intencion,
                                   "confianza": r.confianza, "origen": r.origen, "respuesta": r.texto, "ok": ok})
    return resultados


def escribir_markdown(resultados, ruta):
    lineas = ["# Pruebas conversacionales", "",
              "Generado con `python -m src.prueba_conversacional`. Ningún mensaje está en train.csv ni test.csv.", ""]
    total, aprobados = len(resultados), sum(r["ok"] for r in resultados)
    lineas += [f"**Resultado global: {aprobados}/{total} turnos correctos.**", ""]
    df = pd.DataFrame(resultados)
    lineas += ["| Sección | Turnos correctos |", "|---|---|"]
    for s, g in df.groupby("seccion", sort=False):
        lineas.append(f"| {s} | {g['ok'].sum()}/{len(g)} |")
    for s, g in df.groupby("seccion", sort=False):
        lineas += ["", f"## {s}", ""]
        for n, conv in g.groupby("conversacion"):
            lineas.append(f"**Conversación {n}**" if len(conv) > 1 else f"**Caso {n}**")
            lineas.append("")
            for _, r in conv.iterrows():
                conf = f"{r['confianza']:.2f}" if pd.notna(r["confianza"]) else "-"
                marca = "✅" if r["ok"] else "❌"
                lineas.append(f"- {marca} **Usuario:** {r['mensaje']}  ")
                lineas.append(f"  **Bot:** {r['respuesta']}  ")
                lineas.append(f"  `intención={r['intencion']} · confianza={conf} · origen={r['origen']} · "
                              f"esperado={r['esperado']}`")
            lineas.append("")
    Path(ruta).write_text("\n".join(lineas), encoding="utf-8")


if __name__ == "__main__":
    repetidos = verificar_no_en_dataset()
    if repetidos:
        raise SystemExit(f"Mensajes de prueba presentes en el dataset: {repetidos}")
    res = ejecutar()
    escribir_markdown(res, RAIZ / "results" / "pruebas_conversacionales.md")
    for r in res:
        if not r["ok"]:
            print(f"FALLO [{r['seccion']}] '{r['mensaje']}' -> {r['intencion']}: {r['respuesta'][:90]}")
    print(f"{sum(r['ok'] for r in res)}/{len(res)} turnos correctos. "
          f"Detalle en results/pruebas_conversacionales.md")
