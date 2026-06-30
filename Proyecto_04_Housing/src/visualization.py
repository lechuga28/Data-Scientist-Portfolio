import matplotlib.pyplot as plt


def actual_vs_pred(
    y,
    pred
):

    plt.figure(
        figsize=(8,6)
    )

    plt.scatter(
        y,
        pred
    )

    plt.xlabel(
        "Real"
    )

    plt.ylabel(
        "Predicho"
    )

    plt.savefig(
        "reports/images/prediction.png"
    )

    plt.close()