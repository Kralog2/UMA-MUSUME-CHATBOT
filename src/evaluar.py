"""
Evualacion de los clasificadores para el conjunto de pruebas que se correran independientemente solo se corre una vez despues de que se selecciona el modelo
"""
import json
from pathlib import Path
import joblib
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.metrics import (ConfusionMatrixDisplay, accuracy_score, classification_report,
                             confusion_matrix, precision_recall_fscore_support)

RAIZ = Path(__file__).resolve().parents[1]
DATA, MODELS, RESULTS = RAIZ / "data", RAIZ / "models", RAIZ / "results"
NOMBRES = {"mlp": "Perceptrón multicapa (MLP)", "arbol": "Árbol de decisión"}


def evaluar_modelo(nombre, modelo, X, y, umbral):
    pred = modelo.predict(X)
    conf = modelo.predict_proba(X).max(axis=1)
    p, r, f, _ = precision_recall_fscore_support(y, pred, average="macro", zero_division=0)
    metricas = {
        "modelo": nombre, "accuracy": accuracy_score(y, pred),
        "precision_macro": p, "recall_macro": r, "f1_macro": f,
        "f1_weighted": precision_recall_fscore_support(y, pred, average="weighted", zero_division=0)[2],
        "pct_bajo_umbral": float((conf < umbral).mean()),
        "accuracy_sobre_umbral": float((pred[conf >= umbral] == y[conf >= umbral]).mean()),
    }
    reporte = pd.DataFrame(classification_report(y, pred, output_dict=True, zero_division=0)).T
    reporte.to_csv(RESULTS / f"reporte_{nombre}.csv")

    clases = sorted(set(y))
    cm = confusion_matrix(y, pred, labels=clases)
    fig, ax = plt.subplots(figsize=(11, 10))
    ConfusionMatrixDisplay(cm, display_labels=clases).plot(ax=ax, cmap="Blues", colorbar=False,
                                                           xticks_rotation=90)
    ax.set_title(f"Matriz de confusión – {NOMBRES[nombre]} (test, n={len(y)})")
    fig.tight_layout()
    fig.savefig(RESULTS / f"confusion_{nombre}.png", dpi=120)
    plt.close(fig)

    errores = pd.DataFrame({"texto": X, "real": y, "predicho": pred, "confianza": conf.round(3)})
    errores[errores["real"] != errores["predicho"]].sort_values("confianza", ascending=False) \
        .to_csv(RESULTS / f"errores_{nombre}.csv", index=False)
    return metricas


def main():
    test = pd.read_csv(DATA / "test.csv")
    X, y = test["texto"].tolist(), test["intencion"].to_numpy()
    meta = json.loads((MODELS / "metadata.json").read_text(encoding="utf-8"))
    umbral = meta["umbral_confianza"]

    filas = []
    for nombre in ("mlp", "arbol"):
        modelo = joblib.load(MODELS / f"modelo_{nombre}.joblib")
        filas.append(evaluar_modelo(nombre, modelo, X, y, umbral))
    tabla = pd.DataFrame(filas)
    tabla.to_csv(RESULTS / "comparacion_test.csv", index=False)
    (RESULTS / "metricas_test.json").write_text(
        json.dumps({"n_test": len(y), "umbral_confianza": umbral, "modelo_seleccionado": meta["modelo_seleccionado"],
                    "resultados": filas}, indent=2, ensure_ascii=False), encoding="utf-8")

    pd.set_option("display.width", 140)
    print(f"Conjunto de prueba: {len(y)} ejemplos\n")
    print(tabla.round(4).to_string(index=False))
    print("\nArchivos en results/: comparacion_test.csv, metricas_test.json, reporte_*.csv, confusion_*.png, errores_*.csv")


if __name__ == "__main__":
    main()
