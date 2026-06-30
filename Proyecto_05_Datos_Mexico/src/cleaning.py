import pandas as pd


def load_data(path):

    # Saltar encabezado decorativo
    df = pd.read_csv(
        path,
        skiprows=5
    )

    return df


def clean_data(df):

    df = df.copy()

    # Renombrar columnas útiles
    columnas = [
        "Entidad",
        "GrupoEdad",
        "Extra1",
        "Extra2",
        "Extra3",
        "Extra4",
        "Extra5",
        "Extra6",
        "Extra7",
        "Hombres",
        "Mujeres"
    ]

    df.columns = columnas[:len(df.columns)]

    # eliminar fila repetida del encabezado
    df = df.iloc[1:]

    # limpiar números
    df["Hombres"] = (
        df["Hombres"]
        .astype(str)
        .str.replace(",", "")
    )

    df["Mujeres"] = (
        df["Mujeres"]
        .astype(str)
        .str.replace(",", "")
    )

    df["Hombres"] = (
        pd.to_numeric(
            df["Hombres"],
            errors="coerce"
        )
    )

    df["Mujeres"] = (
        pd.to_numeric(
            df["Mujeres"],
            errors="coerce"
        )
    )

    df.dropna(
        subset=[
            "Hombres",
            "Mujeres"
        ],
        inplace=True
    )

    # total población
    df["Poblacion"] = (
        df["Hombres"]
        +
        df["Mujeres"]
    )

    return df


def save_data(df):

    df.to_csv(
        "data/processed/mexico_clean.csv",
        index=False
    )