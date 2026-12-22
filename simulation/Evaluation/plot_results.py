import matplotlib.pyplot as plt
import numpy as np


# ==========================================================
# Plot AoI vs Position Error
# ==========================================================

def plot_aoi_vs_error(metrics_collectors):

    plt.figure(figsize=(10, 6))

    for name, metrics in metrics_collectors.items():

        plt.scatter(
            metrics.aoi_values,
            metrics.errors,
            s=5,
            alpha=0.3,
            label=name
        )

    plt.xlabel("Age of Information (seconds)")
    plt.ylabel("Position Prediction Error (meters)")
    plt.title("AoI vs Position Prediction Error")

    plt.legend()
    plt.grid(True)

    plt.savefig(
        "aoi_vs_error.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()


# ==========================================================
# Compare Algorithm Performance
# ==========================================================

def plot_algorithm_comparison(metrics_collectors):

    names = []
    stale_rates = []
    rejection_rates = []

    for name, metrics in metrics_collectors.items():

        names.append(name)

        stale_rates.append(
            metrics.stale_acceptance_rate()
        )

        rejection_rates.append(
            metrics.valid_rejection_rate()
        )

    x = np.arange(len(names))
    width = 0.35

    plt.figure(figsize=(10, 6))

    plt.bar(
        x - width / 2,
        stale_rates,
        width,
        label="Stale Acceptance"
    )

    plt.bar(
        x + width / 2,
        rejection_rates,
        width,
        label="Valid Rejection"
    )

    plt.xticks(
        x,
        names,
        rotation=15
    )

    plt.ylabel("Rate")
    plt.title("Algorithm Comparison")

    plt.legend()
    plt.grid(axis="y")

    plt.savefig(
        "algorithm_comparison.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()