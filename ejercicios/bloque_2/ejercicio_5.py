import sys
from pathlib import Path
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from datasets.dataset import df_3

"""
Ejercicio 5 — Desafío integrador

    Escribí una función limpiar_dataset(df) que encapsule
    todos los pasos anteriores y devuelva un df limpio y listo para analizar.
"""


def limpiar_dataset(df):
    df = df.copy()
    cols_cat = ["nombre", "ciudad"]
    cols_num = ["salario", "edad"]

    try:
        # ===== MANEJAR TIPOS =========
        # Importante: limpiar salario ANTES de calcular medianas
        df["salario"] = (
            df["salario"]
            .str.replace("$", "", regex=False)
            .str.replace(".", "", regex=False)
            .str.replace(",", "", regex=False)
            .astype(float)
        )

        # ===== MANEJO DE NULOS =======
        df = df.dropna(subset=["fecha_ingreso"])
        df[cols_num] = df[cols_num].fillna(df[cols_num].median())
        df[cols_cat] = df[cols_cat].fillna("Desconocido")

        # ====== NORMALIZACIÓN ======
        for col in cols_cat:
            df[col] = df[col].str.strip().str.lower().str.title()

        # ====== FECHAS ======
        df["fecha_ingreso"] = pd.to_datetime(df["fecha_ingreso"], format="mixed")
        df["year_ingreso"] = df["fecha_ingreso"].dt.year
        df["month_ingreso"] = df["fecha_ingreso"].dt.month

        # ===== DUPLICADOS ======
        df = df.drop_duplicates(subset=["nombre", "edad", "fecha_ingreso"], keep="last")

        return df

    except KeyError as e:
        print(f"Columna no encontrada: {e}")
    except ValueError as e:
        print(f"Error de conversión de tipos: {e}")
    except Exception as e:
        print(f"Error inesperado: {e}")


if __name__ == "__main__":
    print(df_3)
    df_limpio = limpiar_dataset(df_3)
    print()
    print(df_limpio)
