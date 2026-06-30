import pandas as pd


def load_data(path):

    return pd.read_csv(path)


def clean_data(df):

    df = df.copy()

    numeric = (
        df
        .select_dtypes(
            include="number"
        )
    )

    numeric.fillna(
        numeric.median(),
        inplace=True
    )

    return numeric