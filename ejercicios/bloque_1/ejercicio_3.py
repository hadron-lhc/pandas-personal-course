"""
Ejercicio 3 — Filtros

    - Filtra los registros de personas que viven en "Madrid" o "Lima" y tienen más de 25 años.

    - ¿Cuántos registros quedan?

    - Reescribí ese filtro usando .isin() para las ciudades.
"""

from dataset import df


def filtro_con_isin(df):
    df_filtrado = df.loc[df["ciudad"].isin(["Madrid", "Lima"]) & (df["edad"] > 25)]
    return df_filtrado


def filtro_sin_isin(df):
    df_filtrado = df.loc[
        ((df["ciudad"] == "Madrid") | (df["ciudad"] == "Lima")) & (df["edad"] > 25)
    ]
    return df_filtrado


df_filtrado_incial = filtro_sin_isin(df)
print(df_filtrado_incial)
