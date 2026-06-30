import pandas as pd


def load_data(path):
    return pd.read_csv(path)


def clean_data(df):

    df = df.copy()

    df.drop_duplicates(inplace=True)

    df.dropna(inplace=True)

    return df


def save_processed(df):

    df.to_csv(
        "data/processed/salaries_clean.csv",
        index=False
    )