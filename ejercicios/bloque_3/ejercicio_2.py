import sys
from pathlib import Path
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from datasets.dataset import clientes
from datasets.dataset import ordenes

"""
Ejercicio 2 — Merge

    Haz un LEFT JOIN entre clientes y órdenes.
    ¿Qué clientes no tienen ninguna orden?
    ¿Hay órdenes de clientes que no existen en el Data-Frame de clientes?
"""


def solution(clientes, ordenes):
    df_clientes = clientes.copy()
    df_ordenes = ordenes.copy()

    df_join = pd.merge(
        df_clientes, df_ordenes, left_on="id", right_on="id_cliente", how="left"
    )

    df_join_inv = pd.merge(
        df_ordenes, df_clientes, left_on="id_cliente", right_on="id", how="left"
    )

    # Ordenes de clientes que no existen
    df_clientes_inexistentes = df_join_inv[df_join_inv["id"].isnull()]

    print(df_clientes_inexistentes)

    # Clientes sin orden
    df_sin_ordenes = df_join[df_join["id_orden"].isnull()]

    print("clientes sin orden")
    print(df_sin_ordenes)

    return df_join


if __name__ == "__main__":
    df = solution(clientes, ordenes)
    # print(df)
