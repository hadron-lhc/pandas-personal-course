import pandas as pd
from datasets.dataset import df_3
import numpy as np

df = df_3

# ===== Operaciones vectorizadas ========
df["salario_anual"] = df["salario"] * 12
df["nombre_ciudad"] = df["nombre"] + " - " + df["ciudad"]


# ======== Map ==========
df["ciudad_codigo"] = df["ciudad"].map({"Madrid": "MAD", "Lima": "LIM", "Ba": "BAI"})


# ==== Apply ========
# Para aplicar funciones
df["categoria"] = df["salario"].apply(lambda x: "alto" if x > 4000 else "bajo")


# ===== np.select ======
condiciones = [df["salario"] > 45000, df["salario"] > 30000]
valores = ["alto", "medio"]

df["categoria"] = np.select(condiciones, valores, default="bajo")


# ====== Apply vs Map ========
# Vectorización — operación simple sobre toda la columna
df["salario_con_bonus"] = df["salario"] * 1.10

# map — reemplazo de valores con diccionario
df["activo"] = df["activo"].map({True: "Sí", False: "No"})


# apply con función compleja — cuando la lógica depende de múltiples columnas
def calcular_bonus(row):
    if row["ciudad"] == "Madrid" and row["salario"] > 40000:
        return row["salario"] * 0.15
    return row["salario"] * 0.10


df["bonus"] = df.apply(calcular_bonus, axis=1)  # axis=1 para operar por fila


# ========= Reshaping: melt y pivot =========
df_wide = pd.DataFrame(
    {
        "nombre": ["Ana", "Luis"],
        "enero": [1000, 1500],
        "febrero": [1100, 1600],
        "marzo": [1200, 1700],
    }
)

df_long = df_wide.melt(
    id_vars="nombre",  # columna que se mantiene fija
    var_name="mes",  # nombre de la nueva columna con los meses
    value_name="ventas",  # nombre de la nueva columna con los valores
)
#   nombre      mes  ventas
#      Ana    enero    1000
#      Ana  febrero    1100
#     Luis    enero    1500

# Pivot: convierte de formato long a wide (de filas a columnas)
df_wide_again = df_long.pivot(index="nombre", columns="mes", values="ventas")


# ===== Merge y Concat ========
# Equivale al JOIN en SQL
clientes = pd.DataFrame({"id": [1, 2, 3], "nombre": ["Ana", "Luis", "Sara"]})

ordenes = pd.DataFrame(
    {
        "id_cliente": [1, 1, 2, 4],
        "producto": ["A", "B", "A", "C"],
        "monto": [100, 200, 150, 300],
    }
)

# INNER JOIN — solo los que están en ambos
pd.merge(clientes, ordenes, left_on="id", right_on="id_cliente", how="inner")

# LEFT JOIN — todos los clientes, tengan o no órdenes
pd.merge(clientes, ordenes, left_on="id", right_on="id_cliente", how="left")


# Detectar los registros sin match después de un LEFT JOIN
df_merged = pd.merge(clientes, ordenes, left_on="id", right_on="id_cliente", how="left")
df_sin_ordenes = df_merged[df_merged["producto"].isnull()]


# Concat: Para apilar Data Frames (equivale a UNION en SQL)
df_2022 = {...}
df_2023 = {...}
df_total = pd.concat([df_2022, df_2023], axis=0, ignore_index=True)


# ======= Manejo avanzado de fechas ==========
# Diferencia entre fechas
df["dias_en_empresa"] = (pd.Timestamp.today() - df["fecha_ingreso"]).dt.days

# Filtrar por rango de fechas
df[df["fecha_ingreso"] > "2021-01-01"]
df[df["fecha_ingreso"].between("2021-01-01", "2022-01-01")]

# Resampleo — agrupar por período de tiempo
df.set_index("fecha_ingreso").resample("M").sum()  # suma mensual
df.set_index("fecha_ingreso").resample("Q").mean()  # media trimestral


if __name__ == "__main__":
    print(df_3)
