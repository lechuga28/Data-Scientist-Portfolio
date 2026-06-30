def top_states(
        df,
        column
):

    return (

        df

        .sort_values(
            column,
            ascending=False
        )

        .head(10)
    )


def bottom_states(
        df,
        column
):

    return (

        df

        .sort_values(
            column
        )

        .head(10)
    )


def kpis(
        df,
        column
):

    return {

        "total":
        df[
            column
        ].sum(),

        "average":
        df[
            column
        ].mean(),

        "max":
        df[
            column
        ].max()

    }