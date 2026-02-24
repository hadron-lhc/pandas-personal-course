import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from datasets.dataset import df_3

"""
Ejercicio 1 — Nulos

    Calculá el porcentaje de nulos por columna.
    Luego aplicá una estrategia distinta para
    cada columna con nulos y justificá tu elección.
"""


def conteo_nulos(df):
    report = {
        "nulos_por_columna": df.isnull().sum(),
        "porcentaje_nulos": df.isnull().mean() * 100,
    }
    return report


def solution(df):
    # Eliminar si hay una fecha_ingreso nula
    df = df.copy()
    df = df.dropna(subset=["fecha_ingreso"])

    # Arreglar los tipos
    df["salario"] = (
        df["salario"]
        .str.replace("$", "", regex=False)
        .str.replace(".", "", regex=False)  # elimina separador de miles europeo
        .str.replace(",", "", regex=False)  # elimina separador de miles americano
        .astype(float)
    )

    # Rellenar con la mediana en edad y salario
    df["salario"] = df["salario"].fillna(df["salario"].median())
    df["edad"] = df["edad"].fillna(df["edad"].median())

    # Rellenar nulos en nombre y ciudad
    df["nombre"] = df["nombre"].fillna("Desconocido")
    df["ciudad"] = df["ciudad"].fillna("Desconocido")

    return df


if __name__ == "__main__":
    print(df_3)
    result = solution(df_3)
    report = conteo_nulos(df_3)

    print(result)
