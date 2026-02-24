import pandas as pd
from pathlib import Path

script_dir = Path(__file__).resolve().parent
workspace_dir = script_dir.parent.parent.parent
dataset_path = workspace_dir / "datasets" / "customer_segmentation_mixed.csv"

s = pd.Series([10, 20, 30], index=["a", "b", "c"])

df = pd.DataFrame(
    {
        "nombre": ["Ana", "Laura", "Milagros"],
        "Age": [19, 21, 22],
        "Gender": ["MDP", "CABA", "BHI"],
    }
)


def inspeccion_df(df):
    print(df.shape)
    print(df.dtypes)
    print(df.head(10))
    print(df.tail(5))
    print(df.info())
    print(df.describe())
    return


def filtro_loc(df):
    df_filtrado = df.loc[0:20, ["Age", "Gender"]]
    return df_filtrado


def filtro_iloc(df):
    element = df.iloc[3, 1]
    df_filtrado = df.iloc[0:20, 0:3]
    return element, df_filtrado


def filtros_booleanos(df):
    # Condición simple
    df[df["Age"] > 30]

    # Múltiples condiciones — usá & (and) y | (or), con paréntesis obligatorios
    df[(df["Age"] > 30) & (df["Gender"] == "Male")]

    # Negación
    df[~(df["Gender"] == "Female")]

    # isin: equivalente al IN de SQL
    df[df["Gender"].isin(["Male"])]

    # Combinar filtro con selección de columnas
    df.loc[df["Age"] > 30, ["Age", "Gender"]]

    return df


df_costumer = pd.read_csv(dataset_path)

elemento_filtrado_iloc, df_filtrado_iloc = filtro_iloc(df_costumer)
print(elemento_filtrado_iloc)
print(df_filtrado_iloc)
print(filtros_booleanos(df_costumer).head())
print(df_costumer.head())
