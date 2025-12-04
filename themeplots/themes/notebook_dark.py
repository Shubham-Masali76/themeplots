from __future__ import annotations

from .base import Theme, register_theme


_notebook_dark = Theme(
    name="notebook_dark",
    display_name="Notebook Dark",
    category="notebook",
    tone="dark",
    palette_discrete=[
        "#8dd3c7",
        "#ffffb3",
        "#bebada",
        "#fb8072",
        "#80b1d3",
        "#fdb462",
        "#b3de69",
        "#fccde5",
        "#d9d9d9",
        "#bc80bd",
    ],
    palette_sequential=[
        "#000000",
        "#1b1b2f",
        "#303852",
        "#3f4f72",
        "#4e668f",
        "#5f7ead",
        "#7695c4",
        "#9bb5d9",
        "#c1d2ec",
    ],
    background="#111827",
    axes_background="#111827",
    grid_color="#374151",
    grid_style="solid",
    font_family="DejaVu Sans",
    font_monospace="DejaVu Sans Mono",
    font_scale=1.0,
    title_size_factor=1.25,
    line_width=2.0,
    marker_size=7.0,
    colorblind_safe=False,
    high_contrast=True,
)

register_theme(_notebook_dark)
