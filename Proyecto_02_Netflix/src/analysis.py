def content_type(df):

    return (
        df["type"]
        .value_counts()
    )


def top_countries(df):

    return (
        df["country"]
        .value_counts()
        .head(10)
    )


def top_genres(df):

    return (
        df["listed_in"]
        .str.split(",")

        .explode()

        .str.strip()

        .value_counts()

        .head(10)
    )


def content_by_year(df):

    return (
        df
        .groupby(
            "release_year"
        )
        .size()
    )