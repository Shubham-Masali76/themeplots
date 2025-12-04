from __future__ import annotations

import matplotlib.pyplot as plt
import seaborn as sns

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
    themeplots.use(theme_name, libraries=["matplotlib", "seaborn"])  # seaborn builds on MPL

    tips = sns.load_dataset("tips")

    fig, axes = plt.subplots(2, 3, figsize=(12, 7))
    ax_box, ax_violin, ax_bar, ax_line, ax_scatter, ax_heatmap = axes.ravel()

    # Box plot
    sns.boxplot(data=tips, x="day", y="total_bill", hue="sex", ax=ax_box)
    ax_box.set_title("Box plot")

    # Violin plot
    sns.violinplot(data=tips, x="day", y="total_bill", hue="sex", split=True, ax=ax_violin)
    ax_violin.set_title("Violin plot")

    # Bar plot (categorical)
    sns.barplot(data=tips, x="day", y="total_bill", ax=ax_bar)
    ax_bar.set_title("Bar plot")

    # Line plot (time-like)
    tips_sorted = tips.sort_values("size")
    sns.lineplot(data=tips_sorted, x="size", y="total_bill", ax=ax_line)
    ax_line.set_title("Line plot")

    # Scatter plot
    sns.scatterplot(data=tips, x="total_bill", y="tip", hue="time", ax=ax_scatter)
    ax_scatter.set_title("Scatter plot")

    # Heatmap (pivoted)
    pivot = tips.pivot_table(index="day", columns="time", values="total_bill", aggfunc="mean")
    sns.heatmap(pivot, annot=True, fmt=".1f", ax=ax_heatmap)
    ax_heatmap.set_title("Heatmap")

    fig.suptitle(f"Seaborn charts - theme: {theme_name}")
    fig.tight_layout()
    plt.show()


def main() -> None:
    print("Available themes:", themeplots.available_themes())
    for theme_name in THEMES:
        demo_for_theme(theme_name)


if __name__ == "__main__":
    main()
