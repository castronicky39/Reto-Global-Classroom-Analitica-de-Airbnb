import numpy as np
import pandas as pd

TIMES_SQUARE = (40.7580, -73.9855)

def add_features(df):
    """Agrega variables derivadas (recibe y devuelve un DataFrame)."""
    df = df.copy()
    lat1, lon1 = np.radians(df["latitude"]), np.radians(df["longitude"])
    lat2, lon2 = np.radians(TIMES_SQUARE[0]), np.radians(TIMES_SQUARE[1])
    a = np.sin((lat2 - lat1) / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin((lon2 - lon1) / 2) ** 2
    df["dist_centro_km"] = 6371 * 2 * np.arcsin(np.sqrt(a))
    df["log_precio"] = np.log1p(df["price"])
    cap = df["accommodates"].clip(lower=1)
    df["precio_por_persona"] = df["price"] / cap
    df["camas_por_persona"] = df["beds"] / cap
    return df
