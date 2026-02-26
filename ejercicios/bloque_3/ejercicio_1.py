import sys
from pathlib import Path
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from datasets.dataset import ordenes

"""
Ejercicio 1 — Columnas derivadas

    Agrega al Data Frame de órdenes una columna categoria_monto usando np.select
    con tres categorías:
                         "bajo" (menos de 100),
                         "medio" (entre 100 y 200),
                         "alto" (más de 200).
"""


def solution(df):
    df = df.copy()

    condiciones = [
        df["monto"] < 100,
        df["monto"] <= 200,
        df["monto"] > 200,
    ]
    categorias = ["bajo", "medio", "alto"]

    df["categoria_monto"] = np.select(condiciones, categorias, default="bajo")

    return df


if __name__ == "__main__":
    print(ordenes)
    print()
    ordenes_completa = solution(ordenes)
    print(ordenes_completa)
