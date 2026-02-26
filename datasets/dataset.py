import numpy as np
import pandas as pd

# ========== DATAFRAME ===================

np.random.seed(42)
df_1 = pd.DataFrame(
    {
        "nombre": [
            "Ana",
            "Luis",
            "Sara",
            "Pedro",
            "Marta",
            "Jorge",
            None,
            "Claudia",
            "Tomás",
            "Elena",
        ],
        "edad": [28, 35, 22, None, 41, 29, 33, None, 27, 38],
        "ciudad": [
            "Madrid",
            "BA",
            "Lima",
            "Madrid",
            "Lima",
            None,
            "BA",
            "Madrid",
            "Lima",
            "BA",
        ],
        "salario": [32000, 45000, 28000, 51000, None, 39000, 47000, 35000, None, 42000],
    }
)

df_2 = pd.DataFrame(
    {
        "nombre": ["Juan", "Martin", "Javier", "Valentin", "Agustina"],
        "salario": [None, None, 3000, 23000, 17000],
        "ciudad": ["Bahia Blanca", "Tigre", None, "Mar del Plata", "Palermo"],
        "activo": [True, False, False, True, None],
    }
)

df_3 = pd.DataFrame(
    {
        "nombre": ["  ana ", "LUIS", "Sara", "sara", "Pedro", "Marta", None],
        "edad": [28, 35, 22, 22, None, 41, 29],
        "ciudad": ["Madrid", "buenos aires", "Lima ", "Lima", "MADRID", None, "BA"],
        "salario": ["$32,000", "$45.000", "51000", "$51,000", None, "$39,000", "47000"],
        "fecha_ingreso": [
            "2021-03-01",
            "15/06/2020",
            "2022-01-10",
            "2022-01-10",
            "2020-08-23",
            None,
            "2021-11-30",
        ],
    }
)

clientes = pd.DataFrame(
    {
        "id": [1, 2, 3, 4, 5],
        "nombre": ["Ana", "Luis", "Sara", "Pedro", "Marta"],
        "ciudad": ["Madrid", "BA", "Lima", "Madrid", "Lima"],
        "fecha_registro": [
            "2020-03-15",
            "2021-07-22",
            "2019-11-05",
            "2022-01-10",
            "2020-08-30",
        ],
    }
)

ordenes = pd.DataFrame(
    {
        "id_orden": [101, 102, 103, 104, 105, 106, 107],
        "id_cliente": [1, 1, 2, 3, 3, 5, 9],
        "producto": ["A", "B", "A", "C", "A", "B", "C"],
        "monto": [100, 250, 180, 90, 210, 300, 150],
        "fecha_orden": [
            "2021-06-01",
            "2021-08-15",
            "2022-03-10",
            "2020-12-05",
            "2021-09-18",
            "2022-05-22",
            "2021-11-30",
        ],
    }
)

if __name__ == "__main__":
    pass
