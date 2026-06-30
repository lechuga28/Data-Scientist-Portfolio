import matplotlib.pyplot as plt


def create_chart(
    data,
    title,
    filename
):

    plt.figure(
        figsize=(12,6)
    )

    data.plot(
        kind="bar"
    )

    plt.title(
        title
    )

    plt.xticks(
        rotation=45
    )

    plt.tight_layout()

    plt.savefig(
        f"reports/images/{filename}"
    )

    plt.close()