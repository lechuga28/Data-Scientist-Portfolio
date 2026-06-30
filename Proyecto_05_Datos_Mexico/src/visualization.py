import matplotlib.pyplot as plt


def chart(
        df,
        x,
        y,
        title,
        filename
):

    plt.figure(
        figsize=(12,6)
    )

    plt.bar(
        df[x],
        df[y]
    )

    plt.xticks(
        rotation=90
    )

    plt.title(
        title
    )

    plt.tight_layout()

    plt.savefig(
        f"reports/images/{filename}"
    )

    plt.close()