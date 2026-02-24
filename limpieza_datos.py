from datasets.dataset import df_2
import pandas as pd


# ==================================
#         manejo de nulos
# ==================================


# Detectar
def conteo_nulos(df):
    report = {
        "nulos_por_columna": df.isnull().sum(),
        "porcentaje_nulos": df.isnull().mean() * 100,
    }
    return report


# Eliminar
def eliminar_nulos(df):
    df.dropna(thresh=3)  # elimina filas con menos de 3 valores no-nulos
    df.dropna(subset=["salario"])  # Solo si tiene nulo en salario
    df.dropna()  # elimina filas con cualquier nulo
    return


# Imputar
def imputar_nulos(df):
    df["salario"].fillna(df["salario"].mean())  # media (sensible a outliers)
    df["salario"].fillna(method="ffill")  # forward fill — útil en series temporales
    df["salario"].fillna(method="bfill")  # backward fill
    df["salario"].fillna(df["salario"].median())  # mediana (más robusta)


# ==================================
#         tipos incorrectos
# ==================================


def arreglar_valores_sucios(df):
    df["precio"] = df["precio"].str.replace("$", "", regex=False)
    df["precio"] = df["precio"].str.replace(",", ".", regex=False)
    df["precio"] = df["precio"].astype(float)


def arreglar_tipos(df):
    df["fecha"] = pd.to_datetime(df["fecha"])  # string → datetime
    df["precio"] = df["precio"].astype(float)  # object → float
    df["categoria"] = df["categoria"].astype("category")  # ahorra memoria
    df["activo"] = df["activo"].astype(bool)


# ==================================
#           Duplicados
# ==================================


def manejar_duplicados(df):
    df.duplicated().sum()  # cuántos duplicados hay
    df[df.duplicated()]  # ver cuáles son
    df.drop_duplicates()  # eliminar todos
    df.drop_duplicates(subset=["id"])  # eliminar duplicados solo por columna clave
    df.drop_duplicates(subset=["id"], keep="last")  # quedarse con la última ocurrencia


# ==================================
#          Strings sucias
# ==================================


def limpiar_string(df):
    """
    Flujo tipico de manejo de strings:

    df["col"] = (df["col"]
        .str.strip()
        .str.lower()
        .str.replace("a", "por_b", regex=False))
    """
    df["nombre"] = df["nombre"].str.strip()  # elimina espacios al inicio y final
    df["nombre"] = df["nombre"].str.lower()  # normaliza a minúsculas
    df["nombre"] = df["nombre"].str.title()  # Primera Letra En Mayúscula
    df["col"].str.replace(",", ".", regex=False)  # reemplazo simple
    df["col"].str.contains("Madrid")  # filtro por substring
    df["col"].str.extract(r"(\d+)")  # extraer los números por patrón con regex


# ==================================
#         Manejo de Outliers
# ==================================


def manejo_por_IQR(df):
    Q1 = df["salario"].quantile(0.25)
    Q3 = df["salario"].quantile(0.75)
    IQR = Q3 - Q1

    limite_inferior = Q1 - 1.5 * IQR
    limite_superior = Q3 + 1.5 * IQR

    # Ver los outliers
    df[df["salario"] < limite_inferior | (df["salario"] > limite_superior)]

    # Eliminarlos
    df_limpio = df[
        ~((df["salario"] < limite_inferior) | (df["salario"] > limite_superior))
    ]
    return df_limpio


def main():
    report_nulos = conteo_nulos(df_2)
    print(report_nulos)


if __name__ == "__main__":
    main()
