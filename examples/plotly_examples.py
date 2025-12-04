from __future__ import annotations

import themeplots
import plotly.express as px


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
    themeplots.use(theme_name, libraries=["plotly"])  # apply template

    iris = px.data.iris()
    tips = px.data.tips()

    # Scatter
    fig_scatter = px.scatter(
        iris,
        x="sepal_width",
        y="sepal_length",
        color="species",
        title=f"Scatter (iris) - {theme_name}",
    )
    fig_scatter.show()

    # Line (cumulative sum for demo)
    iris_sorted = iris.sort_values("sepal_length")
    iris_sorted["cum_length"] = iris_sorted["sepal_length"].cumsum()
    fig_line = px.line(
        iris_sorted,
        x="sepal_length",
        y="cum_length",
        color="species",
        title=f"Line (cumulative) - {theme_name}",
    )
    fig_line.show()

    # Bar
    fig_bar = px.bar(
        tips,
        x="day",
        y="total_bill",
        color="time",
        barmode="group",
        title=f"Bar (tips) - {theme_name}",
    )
    fig_bar.show()

    # Box
    fig_box = px.box(
        tips,
        x="day",
        y="total_bill",
        color="time",
        title=f"Box (tips) - {theme_name}",
    )
    fig_box.show()

    # Violin
    fig_violin = px.violin(
        tips,
        x="day",
        y="total_bill",
        color="time",
        box=True,
        points="all",
        title=f"Violin (tips) - {theme_name}",
    )
    fig_violin.show()


def main() -> None:
    print("Available themes:", themeplots.available_themes())
    for theme_name in THEMES:
        demo_for_theme(theme_name)


if __name__ == "__main__":
    main()
