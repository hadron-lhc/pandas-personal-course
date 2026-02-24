import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))

"""
Ejercicio 1 — Inspección
Responde usando código:
   - ¿cuántas filas y columnas tiene?
   - ¿Qué columnas tienen nulos?
   - ¿Cuál es el dtype de cada columna?
"""

from datasets.dataset import df_1

print(f"Cantidad de columnas: {len(df_1.columns)}\n")
print(f"Cantidad de filas: {len(df_1)}\n")
print("Cantidad de nulos por columna: ")
print(df_1.isnull().sum())
print()
print("Tipo de cada columna: ")
print(df_1.dtypes)
