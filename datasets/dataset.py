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

if __name__ == "__main__":
    pass
