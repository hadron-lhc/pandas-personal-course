import sys
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from datasets.dataset import clientes
from datasets.dataset import ordenes

"""
Ejercicio 3 — Fechas

    Convertí fecha_registro y fecha_orden a date-time.
    Calcula cuántos días pasaron entre el
    registro del cliente y su primera orden.
"""


def join(clientes, ordenes):
    df_clientes = clientes.copy()
    df_ordenes = ordenes.copy()

    df_merged = pd.merge(
        df_clientes, df_ordenes, left_on="id", right_on="id_cliente", how="left"
    )

    return df_merged


def depurar(df):
    df = df.copy()

    # Eliminar nulos
    df = df.dropna(subset=["id_cliente"])

    # Ordena de forma ascendente (la fecha más antigua quedará arriba)
    df = df.sort_values("fecha_orden", ascending=True)

    # Quedarse solo con la primer orden
    df = df.drop_duplicates(subset=["id_cliente"], keep="first")

    # Cambiar tipo de fecha
    col_fechas = ["fecha_orden", "fecha_registro"]

    for col in col_fechas:
        df[col] = pd.to_datetime(df[col])  # string → datetime

    # Calcular diferencia de fechas

    df["diferencia_fecha"] = df["fecha_orden"] - df["fecha_registro"]

    return df


if __name__ == "__main__":
    print(clientes)
    print()
    print(ordenes)
    print()
    df_unido = join(clientes, ordenes)
    print(df_unido)
    df_completo = depurar(df_unido)
    print()
    print(df_completo)
