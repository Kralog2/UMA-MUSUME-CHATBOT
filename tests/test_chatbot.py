import json
from pathlib import Path

import pandas as pd
import pytest

from src import exportar_datos
from src.chatbot import Chatbot
from src.prueba_conversacional import PRUEBAS, ejecutar, verificar_no_en_dataset

RAIZ = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="module")
def bot():
    return Chatbot(semilla=7)


@pytest.fixture(scope="module")
def resultados(bot):
    return pd.DataFrame(ejecutar(bot))


#dataset y modelo
def test_dataset_cumple_requisitos():
    assert exportar_datos.validar() == []


def test_modelo_seleccionado_y_umbral():
    meta = json.load(open(RAIZ / "models" / "metadata.json", encoding="utf-8"))
    assert meta["modelo_seleccionado"] in {"mlp", "arbol"}
    assert 0 < meta["umbral_confianza"] < 1
    assert len(meta["clases"]) >= 10


def test_cada_intencion_tiene_tres_respuestas():
    resp = pd.read_csv(RAIZ / "data" / "responses.csv")
    conteo = resp[resp["tipo"] == "intencion"]["intencion"].value_counts()
    assert (conteo >= 3).all()


#evaluación conversacional
def test_mensajes_de_prueba_no_estan_en_el_dataset():
    assert verificar_no_en_dataset() == []


def test_variantes_y_mensajes_nuevos_mayoria_correctos(resultados):
    sub = resultados[resultados["seccion"].str.split(".").str[0].isin(["1", "2", "5"])]
    assert sub["ok"].mean() >= 0.8, sub[~sub["ok"]][["mensaje", "intencion"]]


@pytest.mark.parametrize("seccion", [s for s in PRUEBAS if s.split(".")[0] in {"3", "4", "6", "8", "10", "11", "12", "13"}])
def test_contexto_ambiguedad_y_reinicio_sin_fallos(resultados, seccion):
    sub = resultados[resultados["seccion"] == seccion]
    assert sub["ok"].all(), sub[~sub["ok"]][["mensaje", "intencion", "respuesta"]]


@pytest.mark.parametrize("seccion", [s for s in PRUEBAS if s.split(".")[0] in {"7", "9"}])
def test_regresion_chats_del_usuario(resultados, seccion):
    sub = resultados[resultados["seccion"] == seccion]
    assert sub["ok"].mean() >= 0.95, sub[~sub["ok"]][["mensaje", "intencion", "respuesta"]]


def test_contexto_se_usa_y_no_solo_se_guarda(bot):
    bot.reiniciar()
    bot.responder("¿quién es Mejiro McQueen?")
    r = bot.responder("¿y en qué distancia le conviene correr?")
    assert "Mejiro McQueen" in r.texto
    r = bot.responder("¿y Rice Shower?")
    assert r.origen == "contexto" and "Rice Shower" in r.texto


def test_reinicio_borra_contexto(bot):
    bot.responder("¿quién es Gold Ship?")
    assert bot.gestor.ctx["personaje"] == "Gold Ship"
    r = bot.responder("/reiniciar")
    assert r.intencion == "_reinicio"
    assert bot.gestor.ctx["personaje"] is None and bot.gestor.historial == []


def test_mensaje_vacio(bot):
    assert bot.responder("   ").intencion == "_vacio"


def test_respuestas_varian(bot):
    vistas = set()
    for _ in range(15):
        bot.reiniciar()
        vistas.add(bot.responder("hola").texto)
    assert len(vistas) >= 2


def test_si_a_una_pregunta_del_bot_ejecuta_la_oferta():
    for semilla in range(30):
        bot = Chatbot(semilla=semilla)
        if "¿Quieres" in bot.responder("que es umamusume").texto:
            r = bot.responder("sí")
            assert r.intencion == "_oferta" and "cartas de soporte" in r.texto
            assert bot.responder("las cartas").intencion == "cartas_soporte"
            return
    pytest.fail("ninguna semilla eligió la variante con pregunta")


def test_si_dentro_de_una_frase_no_cuenta_como_afirmacion():
    bot = Chatbot(semilla=0)
    bot.responder("hola buenas")
    assert bot.responder("si soy nuevo que uma uso").intencion != "_oferta"


def test_elegir_opcion_de_una_oferta_por_ordinal():
    for semilla in range(30):
        bot = Chatbot(semilla=semilla)
        if "personajes, stats" in bot.responder("asdf qwer").texto:
            assert bot.responder("claro").intencion == "_oferta"
            assert bot.responder("la segunda").intencion == "stats_funcion"
            return
    pytest.fail("ninguna semilla eligió la variante con opciones")
