"""Draws underfit / good fit / overfit curves on the same noisy points.

Run locally (python overfitting_demo.py) or paste into Google Colab.
Saves overfitting_demo.png next to this script.
"""
import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(0)
x = np.sort(rng.uniform(0, 1, 12))
true_fn = lambda t: np.sin(2 * np.pi * t)
y = true_fn(x) + rng.normal(0, 0.25, x.size)

x_test = np.sort(rng.uniform(0, 1, 60))
y_test = true_fn(x_test) + rng.normal(0, 0.25, x_test.size)

grid = np.linspace(0, 1, 300)
cases = [
    (1, "Underfit (degree 1)\nstraight line, misses the pattern"),
    (3, "Good fit (degree 3)\nfollows the trend"),
    (11, "Overfit (degree 11)\nwiggles through every point"),
]

fig, axes = plt.subplots(1, 3, figsize=(15, 4.2), sharey=True)
for ax, (deg, title) in zip(axes, cases):
    poly = np.polynomial.Chebyshev.fit(x, y, deg, domain=[0, 1])
    fit = poly
    train_err = np.mean((fit(x) - y) ** 2)
    test_err = np.mean((fit(x_test) - y_test) ** 2)

    ax.plot(grid, true_fn(grid), "--", color="gray", label="true pattern")
    ax.scatter(x, y, color="tab:blue", zorder=3, label="train points")
    ax.scatter(x_test, y_test, color="tab:orange", marker="x", zorder=3, label="test points")
    ax.plot(grid, fit(grid), color="tab:red", linewidth=2, label="model")
    ax.set_ylim(-2.5, 2.5)
    ax.set_title(title, fontsize=11)
    ax.set_xlabel(f"train error {train_err:.3f}   test error {test_err:.3f}")

axes[0].legend(loc="upper right", fontsize=8)
fig.tight_layout()
fig.savefig("overfitting_demo.png", dpi=130)
print("saved overfitting_demo.png")
