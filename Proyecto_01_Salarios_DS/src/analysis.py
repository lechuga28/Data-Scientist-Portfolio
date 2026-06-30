def salary_by_job(df):

    return (
        df
        .groupby("job_title")
        ["salary_in_usd"]
        .mean()
        .sort_values(
            ascending=False
        )
        .head(10)
    )


def salary_by_country(df):

    return (
        df
        .groupby(
            "company_location"
        )
        ["salary_in_usd"]
        .mean()
        .sort_values(
            ascending=False
        )
        .head(10)
    )


def salary_by_experience(df):

    return (
        df
        .groupby(
            "experience_level"
        )
        ["salary_in_usd"]
        .mean()
    )