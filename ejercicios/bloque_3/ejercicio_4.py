import pandas as pd

"""
Ejercicio 4 — Melt

    Imagina que tienes este Data-Frame de ventas mensuales y
    necesitas convertirlo a formato long para poder graficarlo:
"""

ventas = pd.DataFrame(
    {
        "vendedor": ["Ana", "Luis", "Sara"],
        "enero": [1000, 1500, 1200],
        "febrero": [1100, 1400, 1300],
        "marzo": [1050, 1600, 1250],
    }
)


def solution(df):
    df = df.copy()
    df_long = df.melt(id_vars="vendedor", var_name="mes", value_name="ventas")

    total_ventas = df_long.groupby("vendedor")["ventas"].sum()

    print(f"Ventas por vendedor: {total_ventas}")

    return df_long


if __name__ == "__main__":
    print(ventas)
    print()
    df_solution = solution(ventas)
    print(df_solution)
