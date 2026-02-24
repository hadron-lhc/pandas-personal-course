import sys
from pathlib import Path
from ejercicio_2 import normalizar_ciudad_nombre, convertir_precio

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

from datasets.dataset import df_3


"""
Ejercicio 3 — Duplicados

    Detecta filas duplicadas. ¿Son duplicados reales o parciales?
    Elimínalos apropiadamente.
"""


def limpiar_duplciados(df):
    df_tmp = df.copy()

    cantidad_duplicados = df_tmp.duplicated().sum()  # cuántos duplicados hay

    print(f"Cantidad de duplicados totales: {cantidad_duplicados}")

    df_tmp = df_tmp.drop_duplicates(
        subset=["nombre", "fecha_ingreso", "edad"], keep="last"
    )
    print("Duplicados limpios")
    return df_tmp


if __name__ == "__main__":
    df_cn_normalizado = normalizar_ciudad_nombre(df_3)
    df_limpio = convertir_precio(df_cn_normalizado)
    df_final = limpiar_duplciados(df_limpio)
    print(df_final)
