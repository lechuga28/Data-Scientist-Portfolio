import pandas as pd


def load_data(path):

    return pd.read_csv(
        path,
        low_memory=False
    )


def clean_data(df):

    df = df.copy()

    columnas = [
        "Start_Time",
        "Severity",
        "State",
        "Weather_Condition",
        "Temperature(F)"
    ]

    df = df[columnas]

    print("Columnas seleccionadas")

    df.dropna(
        inplace=True
    )

    print("Nulos eliminados")

    df["Start_Time"] = (
        pd.to_datetime(
            df["Start_Time"],
            format="ISO8601",
            errors="coerce"
        )
    )

    # eliminar fechas inválidas
    df = (
        df[
            df["Start_Time"]
            .notna()
        ]
    )

    print("Fechas convertidas")

    df["Hour"] = (
        df["Start_Time"]
        .dt.hour
    )

    df["Month"] = (
        df["Start_Time"]
        .dt.month
    )

    return df


def save_processed(df):

    df.to_csv(
        "data/processed/accidents_clean.csv",
        index=False
    )