import pandas as pd


def load_data(path):

    return pd.read_csv(path)


def clean_data(df):

    df = df.copy()

    df.drop_duplicates(inplace=True)

    df["date_added"] = pd.to_datetime(
        df["date_added"],
        errors="coerce"
    )

    df["country"] = (
        df["country"]
        .fillna("Unknown")
    )

    df["director"] = (
        df["director"]
        .fillna("No Director")
    )

    return df


def save_processed(df):

    df.to_csv(
        "data/processed/netflix_clean.csv",
        index=False
    )