def top_states(df):

    return (
        df["State"]
        .value_counts()
        .head(10)
    )


def accidents_hour(df):

    return (
        df["Hour"]
        .value_counts()

        .sort_index()
    )


def severity(df):

    return (
        df["Severity"]
        .value_counts()
    )


def weather(df):

    return (
        df["Weather_Condition"]
        .value_counts()
        .head(10)
    )


def accidents_month(df):

    return (
        df["Month"]
        .value_counts()

        .sort_index()
    )