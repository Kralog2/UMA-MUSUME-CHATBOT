"""
Se entrenan y se seleccionan modelos de arbol y mlp
Para el mlp es una red neuronal de propagacion hacia adelante
Para el arbol de decision es un clasificador interpetrable basado en reglas de si y no
"""
import json
import platform
from datetime import datetime
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import sklearn
from sklearn.model_selection import GridSearchCV, StratifiedKFold, cross_val_predict
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.tree import DecisionTreeClassifier

from src.conocimiento import cargar_nombres, cargar_vocabulario_extra
from src.preprocesamiento import NormalizadorTexto, construir_vectorizador

RAIZ = Path(__file__).resolve().parents[1]
DATA, MODELS, RESULTS = RAIZ / "data", RAIZ / "models", RAIZ / "results"
SEMILLA = 42
CV = StratifiedKFold(n_splits=5, shuffle=True, random_state=SEMILLA)
MARGEN_AMBIGUEDAD = 0.15


def crear_pipeline(clasificador, nombres, palabras_extra=None) -> Pipeline:
    if palabras_extra is None:
        palabras_extra = cargar_vocabulario_extra(DATA)
    return Pipeline([
        ("normalizar", NormalizadorTexto(nombres=tuple(nombres), palabras_extra=tuple(palabras_extra))),
        ("tfidf", construir_vectorizador(usar_caracteres=True)),
        ("clf", clasificador),
    ])


def rejillas():
    caracteres = construir_vectorizador(True).transformer_list[1][1]
    con_sin_caracteres = [caracteres, "drop"]
    return {
        "mlp": (
            MLPClassifier(solver="adam", activation="relu", max_iter=600, random_state=SEMILLA),
            {
                "tfidf__caracteres": con_sin_caracteres,
                "clf__hidden_layer_sizes": [(64,), (128,), (128, 64)],
                "clf__alpha": [1e-4, 1e-2],
            },
        ),
        "arbol": (
            DecisionTreeClassifier(random_state=SEMILLA),
            {
                "tfidf__caracteres": con_sin_caracteres,
                "clf__criterion": ["gini", "entropy"],
                "clf__max_depth": [None, 30],
                "clf__min_samples_leaf": [1, 2],
                "clf__class_weight": [None, "balanced"],
            },
        ),
    }


def describir_params(params: dict) -> dict:
    salida = {}
    for k, v in params.items():
        if k == "tfidf__caracteres":
            v = "palabras+caracteres" if v != "drop" else "solo palabras"
            k = "representacion"
        salida[k.replace("clf__", "")] = str(v)
    return salida


def compactar(modelo):
    clf = modelo.named_steps["clf"]
    for atributo in ("_optimizer", "_best_coefs", "_best_intercepts"):
        if hasattr(clf, atributo):
            delattr(clf, atributo)
    return modelo


def calibrar_umbral(modelo, X, y) -> dict:
    proba = cross_val_predict(modelo, X, y, cv=CV, method="predict_proba")
    clases = np.unique(y)
    pred = clases[proba.argmax(axis=1)]
    conf = proba.max(axis=1)
    orden = np.sort(proba, axis=1)
    margen = orden[:, -1] - orden[:, -2]
    correctas = pred == y
    umbral = float(np.round(np.percentile(conf[correctas], 5), 2))
    return {
        "umbral_confianza": umbral,
        "margen_ambiguedad": MARGEN_AMBIGUEDAD,
        "oof_accuracy": float(correctas.mean()),
        "oof_errores_bajo_umbral": float((conf[~correctas] < umbral).mean()) if (~correctas).any() else None,
        "oof_correctas_bajo_umbral": float((conf[correctas] < umbral).mean()),
        "oof_ambiguas": float(((conf >= umbral) & (margen < MARGEN_AMBIGUEDAD)).mean()),
    }


def main():
    MODELS.mkdir(exist_ok=True)
    RESULTS.mkdir(exist_ok=True)
    train = pd.read_csv(DATA / "train.csv")
    X, y = train["texto"].tolist(), train["intencion"].to_numpy()
    nombres = cargar_nombres(DATA)
    print(f"Entrenamiento con {len(X)} ejemplos y {len(set(y))} intenciones")

    resumen, mejores = [], {}
    for nombre, (clf, rejilla) in rejillas().items():
        print(f"\n== {nombre}: {np.prod([len(v) for v in rejilla.values()])} configuraciones x 5 particiones")
        busqueda = GridSearchCV(
            crear_pipeline(clf, nombres), rejilla, cv=CV,
            scoring={"f1_macro": "f1_macro", "accuracy": "accuracy"},
            refit="f1_macro", n_jobs=-1,
        )
        busqueda.fit(X, y)
        res = pd.DataFrame(busqueda.cv_results_)
        res["params"] = res["params"].map(lambda p: json.dumps(describir_params(p), ensure_ascii=False))
        cols = ["params", "mean_test_f1_macro", "std_test_f1_macro", "mean_test_accuracy",
                "std_test_accuracy", "mean_fit_time", "rank_test_f1_macro"]
        res[cols].sort_values("rank_test_f1_macro").to_csv(RESULTS / f"cv_{nombre}.csv", index=False)
        i = busqueda.best_index_
        resumen.append({
            "modelo": nombre,
            "mejores_parametros": json.dumps(describir_params(busqueda.best_params_), ensure_ascii=False),
            "cv_f1_macro": res.loc[i, "mean_test_f1_macro"], "cv_f1_macro_std": res.loc[i, "std_test_f1_macro"],
            "cv_accuracy": res.loc[i, "mean_test_accuracy"], "cv_accuracy_std": res.loc[i, "std_test_accuracy"],
            "tiempo_entrenamiento_s": res.loc[i, "mean_fit_time"],
        })
        mejores[nombre] = busqueda.best_estimator_
        joblib.dump(compactar(busqueda.best_estimator_), MODELS / f"modelo_{nombre}.joblib")
        print(f"   mejor: {describir_params(busqueda.best_params_)}")
        print(f"   F1 macro CV = {busqueda.best_score_:.4f} ± {res.loc[i, 'std_test_f1_macro']:.4f}")

    tabla = pd.DataFrame(resumen)
    tabla.to_csv(RESULTS / "comparacion_cv.csv", index=False)
    elegido = tabla.sort_values("cv_f1_macro", ascending=False).iloc[0]["modelo"]
    print(f"\nModelo seleccionado (mayor F1 macro en validación cruzada): {elegido}")

    calibracion = calibrar_umbral(mejores[elegido], X, y)
    print(f"Umbral de confianza calibrado: {calibracion['umbral_confianza']}")
    joblib.dump(compactar(mejores[elegido]), MODELS / "modelo.joblib")

    meta = {
        "modelo_seleccionado": elegido,
        "criterio": "mayor F1 macro promedio en validación cruzada estratificada de 5 particiones sobre train",
        "comparacion_cv": tabla.to_dict(orient="records"),
        **calibracion,
        "clases": sorted(set(y)),
        "n_train": len(X),
        "fecha": datetime.now().isoformat(timespec="seconds"),
        "versiones": {"python": platform.python_version(), "scikit-learn": sklearn.__version__,
                      "numpy": np.__version__, "pandas": pd.__version__},
    }
    (MODELS / "metadata.json").write_text(json.dumps(meta, indent=2, ensure_ascii=False), encoding="utf-8")
    print("Guardado: models/modelo.joblib y models/metadata.json")


if __name__ == "__main__":
    main()
