"""Lógica del tablero (sin Dash): carga del modelo, construcción de la fila de entrada y predicción."""
import json
import math
import os
import sys

import joblib
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
MODELOS = os.path.join(BASE, "modelos")
# features.py debe poder importarse para cargar el modelo serializado
sys.path.insert(0, BASE)
sys.path.insert(0, MODELOS)

AMENIDADES = {
    "has_wifi": "Wifi",
    "has_kitchen": "Cocina",
    "has_air_conditioning": "Aire acondicionado",
    "has_washer": "Lavadora",
    "has_dryer": "Secadora",
    "has_elevator": "Ascensor",
    "has_gym": "Gimnasio",
    "has_dedicated_workspace": "Espacio de trabajo",
    "has_pets_allowed": "Acepta mascotas",
    "has_free_parking": "Parqueadero gratis",
}

TRADUCCION_HABITACION = {
    "Entire home/apt": "Apartamento o casa completa",
    "Private room": "Habitación privada",
    "Shared room": "Habitación compartida",
    "Hotel room": "Habitación de hotel",
}
TRADUCCION_LICENCIA = {"No license": "Sin licencia", "Exempt": "Exento", "Registered": "Registrada"}


def cargar():
    """Carga modelo, metadatos y datos del tablero desde archivos locales."""
    modelo = joblib.load(os.path.join(MODELOS, "modelo_clasificacion.joblib"))
    with open(os.path.join(MODELOS, "metadatos.json"), encoding="utf-8") as f:
        meta = json.load(f)
    datos = pd.read_csv(os.path.join(BASE, "data", "anuncios_tablero.csv"))
    centros = (datos.groupby("neighbourhood_cleansed")[["latitude", "longitude"]].median()
               .to_dict("index"))
    return modelo, meta, datos, centros


def cargar_precio():
    """Carga la regresión final del Tec y sus metadatos, sin entrenar en el servidor."""
    modelo = joblib.load(os.path.join(MODELOS, "modelo_precio_tec.joblib"))
    with open(os.path.join(MODELOS, "metadatos_precio_tec.json"), encoding="utf-8") as f:
        meta = json.load(f)
    return modelo, meta


def construir_fila_precio(valores, meta):
    """Usa las 15 entradas explícitas del formulario, en el orden del pipeline del Tec."""
    fila = {}
    for clave in meta["columnas_entrada"]:
        valor = valores.get(clave)
        if valor is None or valor == "":
            raise ValueError("Complete todos los campos para estimar el precio.")
        if clave in meta["numericas"]:
            valor = float(valor)
            if not math.isfinite(valor):
                raise ValueError("Los valores numéricos deben ser finitos.")
            if (clave.startswith("has_") or clave == "bathroom_shared") and valor not in (0, 1):
                raise ValueError("Seleccione una de las opciones de los campos Sí/No.")
        elif valor not in meta["categoricas"][clave]:
            raise ValueError("Seleccione una opción válida en los campos desplegables.")
        fila[clave] = valor
    return pd.DataFrame([fila], columns=meta["columnas_entrada"])


def predecir_precio(modelo, meta, valores):
    """Devuelve el precio en USD por noche; el precio publicado no es una entrada."""
    fila = construir_fila_precio(valores, meta)
    precio = float(modelo.predict(fila)[0])
    if not math.isfinite(precio):
        raise ValueError("No se pudo obtener una estimación de precio para estos datos.")
    return precio


def construir_fila(valores, meta, centros):
    """Arma el DataFrame de una fila con todas las columnas que espera el modelo.

    `valores` trae lo que ingresa el usuario; el resto se completa con la mediana (numéricas)
    o la moda (categóricas) de los datos de entrenamiento.
    """
    fila = {}
    fila.update(meta["defecto_numericas"])
    fila.update(meta["defecto_categoricas"])
    for clave, valor in valores.items():
        if valor is not None and valor != "":
            fila[clave] = valor
    # la ubicación se toma del centro del barrio elegido
    barrio = fila.get("neighbourhood_cleansed")
    if barrio in centros:
        fila["latitude"] = centros[barrio]["latitude"]
        fila["longitude"] = centros[barrio]["longitude"]
    # coherencia: no se puede ser anfitrión más tiempo que usuario de la plataforma
    fila["host_months_as_user"] = max(fila["host_months_as_user"], fila["host_months_as_host"])
    return pd.DataFrame([fila])[meta["columnas_entrada"]]


def predecir(modelo, meta, centros, valores):
    """Devuelve la probabilidad de que el anuncio sea recomendado."""
    fila = construir_fila(valores, meta, centros)
    return float(modelo.predict_proba(fila)[0, 1])


def etiqueta(prob, umbral=0.5):
    return "Recomendado" if prob >= umbral else "No recomendado"


def filtrar_zona(datos, zona):
    if zona in (None, "Todas"):
        return datos
    return datos[datos["neighbourhood_group_cleansed"] == zona]


def tabla_mapa(datos, zona, max_puntos=3000):
    d = filtrar_zona(datos, zona)
    d = d[d["recomendado"].notna()].copy()
    d["clase"] = d["recomendado"].map({1.0: "Recomendado", 0.0: "No recomendado"})
    if len(d) > max_puntos:
        d = d.sample(max_puntos, random_state=1)
    return d


def tabla_precio(datos, zona):
    d = filtrar_zona(datos, zona)
    t = d.groupby("room_type")["price"].median().round(0).reset_index()
    t["room_type"] = t["room_type"].map(TRADUCCION_HABITACION)
    return t.rename(columns={"room_type": "Tipo de habitación", "price": "Precio mediano por noche (USD)"})


def tabla_recomendados(datos, zona):
    d = filtrar_zona(datos, zona)
    d = d[d["recomendado"].notna()].copy()
    d["Anfitrión"] = d["host_is_superhost"].map({1: "Superanfitrión", 0: "Anfitrión regular"})
    d["Tipo de habitación"] = d["room_type"].map(TRADUCCION_HABITACION)
    t = (d.groupby(["Tipo de habitación", "Anfitrión"])["recomendado"].mean() * 100).round(1).reset_index()
    return t.rename(columns={"recomendado": "% recomendados"})
