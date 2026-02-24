"""
Ejercicio 2 — loc vs iloc
Sobre ese mismo dataset:

    - Con .loc[], seleccioná todos los registros donde el salario sea mayor
      al salario promedio (ignorá los nulos por ahora con dropna()).

    - Con .iloc[], seleccioná las primeras 3 filas y las últimas 2 columnas.

    - ¿Qué pasa si usás df.loc[0:3] vs df.iloc[0:3]? ¿Cuántas filas devuelve cada uno?
"""

from dataset import df


def salario_mayor_al_promedio(df):
    salario_promedio = df["salario"].dropna().mean()
    df_filtrado = df.loc[df["salario"] > salario_promedio]
    return df_filtrado


def primeras_3filas_2columnas(df):
    df_tmp = df.iloc[0:3, -2:]
    return df_tmp


df_filtrado_1 = salario_mayor_al_promedio(df)
df_filtrado_2 = primeras_3filas_2columnas(df)


print(df_filtrado_1)
print()
print(df_filtrado_2)

"""
print(df.loc[0:3]) -- Devuelve 4 filas
print(df.iloc[0:3]) -- Devuelve 3 filas
"""
