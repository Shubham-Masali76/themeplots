from __future__ import annotations

from .base import Theme, register_theme


# A commonly used colorblind-safe palette (inspired by ColorBrewer / Tableau)
_colorblind_palette = [
    "#0072B2",  # blue
    "#D55E00",  # vermillion
    "#009E73",  # green
    "#CC79A7",  # reddish purple
    "#F0E442",  # yellow
    "#56B4E9",  # light blue
    "#E69F00",  # orange
    "#000000",  # black
]

_colorblind_safe = Theme(
    name="colorblind_safe",
    display_name="Colorblind Safe",
    category="accessibility",
    tone="light",
    palette_discrete=_colorblind_palette,
    palette_sequential=[
        "#ffffff",
        "#f7fbff",
        "#e1edf8",
        "#c7dbef",
        "#9ecae1",
        "#6baed6",
        "#4292c6",
        "#2171b5",
        "#084594",
    ],
    background="#ffffff",
    axes_background="#ffffff",
    grid_color="#e0e0e0",
    grid_style="solid",
    font_family="DejaVu Sans",
    font_monospace="DejaVu Sans Mono",
    font_scale=1.0,
    title_size_factor=1.25,
    line_width=1.8,
    marker_size=6.0,
    colorblind_safe=True,
    high_contrast=True,
)

register_theme(_colorblind_safe)
