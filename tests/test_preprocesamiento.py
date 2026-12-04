from pathlib import Path

import joblib

from src.conocimiento import cargar_nombres
from src.preprocesamiento import (NormalizadorTexto, compilar_patron_nombres, limpiar, normalizar,
                                  quitar_acentos, tokenizar)

PATRON = compilar_patron_nombres(cargar_nombres())
MODELO = Path(__file__).resolve().parents[1] / "models" / "modelo.joblib"


def test_quita_acentos_y_conserva_enie():
    assert quitar_acentos("qué habilidad, señor") == "que habilidad, señor"


def test_limpieza_minusculas_signos_y_repeticiones():
    assert limpiar("¡¡Holaaaa!! ¿Qué TAL? 😀 https://x.com") == "hola que tal"


def test_tokenizacion_expande_abreviaturas():
    assert tokenizar("q cartas pa unity pls") == ["que", "cartas", "para", "unity", "por", "favor"]


def test_nombres_y_alias_se_sustituyen():
    assert normalizar("¿Quién es Oguri Cap?", PATRON) == "quien es nombreuma"
    assert normalizar("quien es teio", PATRON) == "quien es nombreuma"
    assert normalizar("info de Mejiro McQueen", PATRON) == "info de nombreuma"


def test_sinonimos_de_escenario_se_unifican():
    assert normalizar("cartas para aoharu hai", PATRON) == "cartas para unitycup"
    assert normalizar("¿Qué es URA Finale?", PATRON) == "que es urafinale"
    assert "nombreuma" in normalizar("que es Haru Urara", PATRON)  


def test_transformacion_consistente_entrenamiento_inferencia():
    modelo = joblib.load(MODELO)
    paso = modelo.named_steps["normalizar"]
    assert isinstance(paso, NormalizadorTexto)
    frases = ["¿Qué cartas uso para Gold Ship en Aoharu?", "holaaa q tal", "¿Para qué sirve el Wit?"]
    assert paso.transform(frases) == [normalizar(f, PATRON) for f in frases]


def test_frase_nueva_produce_vector_no_vacio():
    modelo = joblib.load(MODELO)
    x = modelo[:-1].transform(["kiero sabr q onda con la stamna d mi uma"])
    assert x.nnz > 0
