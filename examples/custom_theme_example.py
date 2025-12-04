from __future__ import annotations

from copy import deepcopy

import matplotlib.pyplot as plt

import themeplots
from themeplots.themes.base import Theme


def main() -> None:
    # Start from an existing theme
    base = themeplots.get_theme("presentation_dark")
    print("Base theme:", base)

    # Create a modified copy
    custom = deepcopy(base)
    custom.name = "my_presentation_dark_variant"
    custom.display_name = "My Presentation Dark Variant"
    custom.palette_discrete = [
        "#FF0000",
        "#00FF00",
        "#0000FF",
        "#FF00FF",
        "#00FFFF",
        "#FFFF00",
    ]
    custom.font_scale = base.font_scale * 1.1

    # Register and use it
    themeplots.register_theme(custom)
    print("Available themes now:", sorted(themeplots.available_themes()))

    themeplots.use(custom, libraries=["matplotlib", "seaborn", "plotly"])

    fig, ax = plt.subplots()
    ax.plot([1, 2, 3], [3, 1, 4])
    ax.set_title("Custom theme in action")
    plt.show()


if __name__ == "__main__":
    main()
