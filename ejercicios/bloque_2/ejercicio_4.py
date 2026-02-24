import sys
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from datasets.dataset import df_3


"""
Ejercicio 4 — Fechas

Convertí fecha_ingreso a datetime. El problema es que
tiene dos formatos distintos mezclados (2021-03-01 y 15/06/2020).
"""


def limpiar_fechas(df):
    df_tmp = df.copy()

    df_tmp = df_tmp.dropna(subset=["fecha_ingreso"])

    return df_tmp


def convertir_fechas(df):
    df = df.copy()
    df["fecha_ingreso"] = pd.to_datetime(
        df["fecha_ingreso"], format="mixed"
    )  # string → datetime

    return df


def desplegar_fecha(df):
    df = df.copy()

    df["year_ingreso"] = df["fecha_ingreso"].dt.year
    df["month_ingreso"] = df["fecha_ingreso"].dt.month

    return df


if __name__ == "__main__":
    print(df_3)

    df_limpio = limpiar_fechas(df_3)
    df_final = convertir_fechas(df_limpio)

    df_fecha_mejorada = desplegar_fecha(df_final)

    print()
    print(df_final)
    print()
    print(df_fecha_mejorada)
