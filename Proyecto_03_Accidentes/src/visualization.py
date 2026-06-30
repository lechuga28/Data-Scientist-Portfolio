import matplotlib.pyplot as plt


def create_chart(
    data,
    title,
    file
):

    plt.figure(
        figsize=(12,6)
    )

    data.plot(
        kind="bar"
    )

    plt.title(title)

    plt.tight_layout()

    plt.savefig(
        f"reports/images/{file}"
    )

    plt.close()