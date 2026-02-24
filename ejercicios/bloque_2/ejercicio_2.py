import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from datasets.dataset import df_3

"""
Ejercicio 2 — Tipos y strings sucios

    La columna salario tiene $, comas y puntos mezclados. Conviértela a float limpio.
    Normaliza ciudad y nombre para que no haya inconsistencias de mayúsculas ni espacios.
"""


def convertir_precio(df):
    df = df.copy()

    salario_limpio = (
        df["salario"]
        .str.replace("$", "", regex=False)
        .str.replace(".", "", regex=False)
        .str.replace(",", "", regex=False)
        .astype(float)
    )

    mediana = salario_limpio.median()  # median() ignora NaN automáticamente

    df["salario"] = salario_limpio.fillna(mediana)
    return df


def normalizar_ciudad_nombre(df):
    df = df.copy()
    cols = ["nombre", "ciudad"]

    for col in cols:
        df[col] = df[col].str.strip().str.lower().str.title()

    return df


if __name__ == "__main__":
    df_precio = convertir_precio(df_3)
    df_final = normalizar_ciudad_nombre(df_precio)
    print(df_final)
