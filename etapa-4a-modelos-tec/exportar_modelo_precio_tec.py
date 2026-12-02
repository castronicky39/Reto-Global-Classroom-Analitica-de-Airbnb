"""Exporta la regresión final del Tec y verifica su reproducción y recarga.

Ejecutar desde la raíz del repositorio:
    python etapa-4a-modelos-tec/exportar_modelo_precio_tec.py
"""
from __future__ import annotations

import argparse
import ast
import hashlib
import json
import re
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import sklearn
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from threadpoolctl import threadpool_limits


def sha256(ruta):
    return hashlib.sha256(ruta.read_bytes()).hexdigest()


def exportar(repo, salida):
    notebook = repo / "etapa-4a-modelos-tec" / "XOXO_FINAL_ML.ipynb"
    csv = repo / "etapa-2-ingenieria-de-datos" / "xoxo_gossip_girl_clean.csv"
    nb = json.loads(notebook.read_text(encoding="utf-8"))
    candidatas = [
        (i, c) for i, c in enumerate(nb["cells"])
        if c["cell_type"] == "code"
        and "preprocess_linear = ColumnTransformer" in "".join(c["source"])
        and "multiple_model.fit(X_m_train, y_m_train)" in "".join(c["source"])
    ]
    if len(candidatas) != 1:
        raise ValueError("No se identificó de forma única la regresión final del notebook.")
    indice, celda = candidatas[0]
    codigo = "".join(celda["source"])
    listas = {}
    for nodo in ast.parse(codigo).body:
        if isinstance(nodo, ast.Assign):
            for destino in nodo.targets:
                if isinstance(destino, ast.Name) and destino.id in (
                    "numeric_features", "categorical_features"
                ):
                    listas[destino.id] = ast.literal_eval(nodo.value)
    numericas = listas["numeric_features"]
    categoricas = listas["categorical_features"]
    columnas = numericas + categoricas
    df = pd.read_csv(csv)
    if df[columnas + ["price"]].isna().any().any():
        raise ValueError("Los datos contienen valores faltantes en las entradas o en price.")
    X_train, X_test, y_train, y_test = train_test_split(
        df[columnas], df["price"], test_size=0.20, random_state=42
    )
    modelo = Pipeline([
        ("preprocessing", ColumnTransformer([
            ("numeric", "passthrough", numericas),
            ("categorical", OneHotEncoder(drop="first", handle_unknown="ignore"), categoricas),
        ])),
        ("model", LinearRegression()),
    ])
    with threadpool_limits(limits=2):
        modelo.fit(X_train, y_train)
        pred = modelo.predict(X_test)
    metricas = {
        "mae_usd": float(mean_absolute_error(y_test, pred)),
        "rmse_usd": float(np.sqrt(mean_squared_error(y_test, pred))),
        "r2": float(r2_score(y_test, pred)),
    }
    texto_guardado = "\n".join(
        "".join(o.get("text", [])) for o in celda.get("outputs", [])
    ).split("TEST")[-1]
    patrones = {
        "mae_usd": (r"Multiple regression MAE:\s*([0-9.]+)", 0.0051),
        "rmse_usd": (r"Multiple regression RMSE:\s*([0-9.]+)", 0.0051),
        "r2": (r"Multiple regression R²:\s*([0-9.]+)", 0.00051),
    }
    referencia = {}
    for clave, (patron, tolerancia) in patrones.items():
        encontrado = re.search(patron, texto_guardado)
        if not encontrado:
            raise ValueError(f"No se encontró la métrica de referencia {clave} en el notebook.")
        referencia[clave] = float(encontrado.group(1))
        if abs(metricas[clave] - referencia[clave]) > tolerancia:
            raise ValueError(
                f"La métrica {clave} no reproduce el notebook: "
                f"{metricas[clave]} frente a {referencia[clave]}."
            )
    salida.mkdir(parents=True, exist_ok=True)
    ruta_modelo = salida / "modelo_precio_tec.joblib"
    joblib.dump(modelo, ruta_modelo)
    recargado = joblib.load(ruta_modelo)
    with threadpool_limits(limits=2):
        pred_recarga = recargado.predict(X_test)
    if not np.allclose(pred, pred_recarga, rtol=1e-12, atol=1e-9):
        raise AssertionError("La recarga cambió las predicciones de prueba.")
    encoder = modelo["preprocessing"].named_transformers_["categorical"]
    meta = {
        "modelo": "Regresión lineal múltiple final del Tec",
        "autoria_modelado": "Integrantes del Tec; notebook XOXO_FINAL_ML.ipynb",
        "objetivo": "price",
        "unidad": "USD por noche",
        "columnas_entrada": columnas,
        "numericas": numericas,
        "categoricas": {
            c: [str(v) for v in valores]
            for c, valores in zip(categoricas, encoder.categories_)
        },
        "defecto_numericas": {c: float(X_train[c].median()) for c in numericas},
        "defecto_categoricas": {c: str(X_train[c].mode().iloc[0]) for c in categoricas},
        "rango_numericas_entrenamiento": {
            c: {"min": float(X_train[c].min()), "max": float(X_train[c].max())}
            for c in numericas
        },
        "particion": {"semilla": 42, "fraccion_prueba": 0.20,
                      "filas_entrenamiento": len(X_train), "filas_prueba": len(X_test)},
        "metricas_prueba": metricas,
        "metricas_impresas_notebook": referencia,
        "validacion": {"metricas_reproducen_notebook": True,
                       "predicciones_conservadas_tras_recarga": True,
                       "max_diferencia_recarga": float(np.max(np.abs(pred - pred_recarga)))},
        "fuentes": {"notebook": notebook.relative_to(repo).as_posix(),
                    "celda_indice_cero": indice, "sha256_notebook": sha256(notebook),
                    "datos": csv.relative_to(repo).as_posix(), "sha256_datos": sha256(csv)},
        "versiones": {"scikit-learn": sklearn.__version__, "numpy": np.__version__,
                      "pandas": pd.__version__, "joblib": joblib.__version__},
        "sha256_modelo": sha256(ruta_modelo),
    }
    ruta_meta = salida / "metadatos_precio_tec.json"
    ruta_meta.write_text(json.dumps(meta, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Modelo guardado: {ruta_modelo}")
    print(f"Metadatos guardados: {ruta_meta}")
    print(f"Entradas: {len(columnas)}; entrenamiento: {len(X_train)}; prueba: {len(X_test)}")
    print(f"MAE: {metricas['mae_usd']:.2f} USD; RMSE: {metricas['rmse_usd']:.2f} USD; R2: {metricas['r2']:.3f}")
    print("Resultados del notebook reproducidos: True")
    print("Predicciones conservadas tras recargar: True")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--salida", type=Path)
    args = parser.parse_args()
    repo = args.repo.resolve()
    salida = args.salida or repo / "etapa-6-despliegue" / "app" / "modelos"
    exportar(repo, salida.resolve())
