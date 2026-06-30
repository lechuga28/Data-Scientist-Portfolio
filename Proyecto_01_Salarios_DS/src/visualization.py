import matplotlib.pyplot as plt


def plot_chart(data, title, file):

    plt.figure(
        figsize=(10, 6)
    )

    data.plot(
        kind="bar"
    )

    plt.title(title)

    plt.xticks(
        rotation=60
    )

    plt.tight_layout()

    plt.savefig(
        f"reports/images/{file}"
    )

    plt.close()