from __future__ import annotations

from .base import Theme, register_theme


_notebook_light = Theme(
    name="notebook_light",
    display_name="Notebook Light",
    category="notebook",
    tone="light",
    palette_discrete=[
        "#3366CC",
        "#DC3912",
        "#FF9900",
        "#109618",
        "#990099",
        "#0099C6",
        "#DD4477",
        "#66AA00",
        "#B82E2E",
        "#316395",
    ],
    palette_sequential=[
        "#f7fbff",
        "#deebf7",
        "#c6dbef",
        "#9ecae1",
        "#6baed6",
        "#4292c6",
        "#2171b5",
        "#08519c",
        "#08306b",
    ],
    background="#ffffff",
    axes_background="#fcfcfc",
    grid_color="#e6e6e6",
    grid_style="solid",
    font_family="DejaVu Sans",
    font_monospace="DejaVu Sans Mono",
    font_scale=1.0,
    title_size_factor=1.25,
    line_width=1.8,
    marker_size=6.0,
    colorblind_safe=False,
    high_contrast=False,
)

register_theme(_notebook_light)
