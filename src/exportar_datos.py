"""
Exporta la base de datos a un csv y valida el dataset
"""
import sys
from pathlib import Path
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from src.conocimiento import cargar_nombres
from src.preprocesamiento import compilar_patron_nombres, normalizar

RAIZ = Path(__file__).resolve().parents[1]
DATA = RAIZ / "data"
XLSX = DATA / "DBCv8.xlsx"

HOJAS = {
    "Characters": "characters.csv", "Knowledge": "knowledge.csv", "Cards": "cards.csv",
    "CardsEffects": "cards_effects.csv", "Races": "races.csv", "Intents": "intents.csv", "Responses": "responses.csv",
    "DataTrain": "train.csv", "DataTest": "test.csv",
}
UMBRAL_CASI_DUPLICADO = 0.9


def exportar():
    for hoja, archivo in HOJAS.items():
        df = pd.read_excel(XLSX, sheet_name=hoja).dropna(how="all")
        df.to_csv(DATA / archivo, index=False, encoding="utf-8")
        print(f"  {hoja:<13} -> data/{archivo:<18} ({len(df)} filas)")


def validar() -> list:
    errores = []
    train = pd.read_csv(DATA / "train.csv")
    test = pd.read_csv(DATA / "test.csv")
    intents = pd.read_csv(DATA / "intents.csv")
    resp = pd.read_csv(DATA / "responses.csv")

    conteo = train["intencion"].value_counts()
    if len(conteo) < 10:
        errores.append(f"Hay {len(conteo)} intenciones (mínimo 10)")
    if len(train) < 200:
        errores.append(f"Hay {len(train)} ejemplos de entrenamiento (mínimo 200)")
    for intencion, n in conteo.items():
        if n < 20:
            errores.append(f"{intencion}: {n} ejemplos (mínimo 20)")
    if len(test) < 50:
        errores.append(f"Hay {len(test)} ejemplos de prueba (mínimo 50)")

    definidas = set(intents["intencion"])
    for nombre, df in (("train", train), ("test", test)):
        sobrantes = set(df["intencion"]) - definidas
        if sobrantes:
            errores.append(f"{nombre} usa intenciones no definidas en Intents: {sobrantes}")

    patron = compilar_patron_nombres(cargar_nombres(DATA))
    ntrain = train["texto"].map(lambda t: normalizar(t, patron))
    ntest = test["texto"].map(lambda t: normalizar(t, patron))
    dup = ntrain[ntrain.duplicated(keep=False)]
    for texto in sorted(set(dup)):
        errores.append(f"Duplicado en train tras normalizar: '{texto}'")
    fuga = set(ntrain) & set(ntest)
    for texto in sorted(fuga):
        errores.append(f"Fuga train/test (idénticos tras normalizar): '{texto}'")

    vec = TfidfVectorizer(tokenizer=str.split, token_pattern=None).fit(ntrain)
    sim = cosine_similarity(vec.transform(ntest), vec.transform(ntrain)).max(axis=1)
    casi = int((sim >= UMBRAL_CASI_DUPLICADO).sum())
    print(f"  Prueba con similitud >= {UMBRAL_CASI_DUPLICADO} respecto a train: {casi}")
    if casi:
        errores.append(f"{casi} ejemplos de prueba casi idénticos a train")

    variantes = resp[resp["tipo"] == "intencion"]["intencion"].value_counts()
    for intencion in definidas:
        if variantes.get(intencion, 0) < 3:
            errores.append(f"{intencion}: {variantes.get(intencion, 0)} variantes de respuesta (mínimo 3)")

    print(f"  Train: {len(train)} ejemplos, {len(conteo)} intenciones "
          f"(min {conteo.min()}, max {conteo.max()} por intención); Test: {len(test)} ejemplos")
    return errores


if __name__ == "__main__":
    print("Exportando hojas del Excel a CSV...")
    exportar()
    print("Validando dataset...")
    errores = validar()
    if errores:
        print("ERRORES:")
        for e in errores:
            print("  -", e)
        sys.exit(1)
    print("Dataset válido.")
