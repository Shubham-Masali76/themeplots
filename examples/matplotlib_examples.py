from __future__ import annotations

import numpy as np
import matplotlib.pyplot as plt

import themeplots


THEMES = [
    "notebook_light",
    "notebook_dark",
    "soft_dark",  # eye-comfort dark theme
    "presentation_light",
    "presentation_dark",
    "dashboard_light",
    "dashboard_dark",
    "print_bw",
    "print_color",
    "colorblind_safe",
    "high_contrast",
]


def demo_for_theme(theme_name: str) -> None:
    print(f"Using theme: {theme_name}")
    themeplots.use(theme_name, libraries=["matplotlib", "seaborn"])  # seaborn for style synergy

    x = np.linspace(0, 10, 100)
    y = np.sin(x)
    y2 = np.cos(x)

    fig, axes = plt.subplots(2, 3, figsize=(12, 7))
    ax_line, ax_scatter, ax_bar, ax_hist, ax_box, ax_violin = axes.ravel()

    # Line plot
    ax_line.plot(x, y, label="sin(x)")
    ax_line.plot(x, y2, label="cos(x)")
    ax_line.set_title("Line plot")
    ax_line.legend()

    # Scatter plot
    rng = np.random.default_rng(0)
    xs = rng.normal(loc=0.0, scale=1.0, size=200)
    ys = rng.normal(loc=0.5, scale=1.5, size=200)
    ax_scatter.scatter(xs, ys, alpha=0.7)
    ax_scatter.set_title("Scatter plot")

    # Bar plot
    categories = ["A", "B", "C", "D"]
    values = [3, 7, 5, 4]
    ax_bar.bar(categories, values)
    ax_bar.set_title("Bar chart")

    # Histogram
    data = rng.normal(size=500)
    ax_hist.hist(data, bins=20)
    ax_hist.set_title("Histogram")

    # Box plot
    data_box = [rng.normal(loc=m, scale=1.0, size=200) for m in (0, 1, 2)]
    ax_box.boxplot(data_box, labels=["g1", "g2", "g3"])
    ax_box.set_title("Box plot")

    # Violin plot
    ax_violin.violinplot(data_box, showmeans=False, showmedians=True)
    ax_violin.set_title("Violin plot")

    fig.suptitle(f"Matplotlib charts - theme: {theme_name}")
    fig.tight_layout()
    plt.show()


def main() -> None:
    print("Available themes:", themeplots.available_themes())
    for theme_name in THEMES:
        demo_for_theme(theme_name)


if __name__ == "__main__":
    main()
