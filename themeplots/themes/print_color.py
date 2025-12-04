from __future__ import annotations

from .base import Theme, register_theme


_print_color = Theme(
    name="print_color",
    display_name="Print Color",
    category="print",
    tone="light",
    palette_discrete=[
        "#1B9E77",  # teal green
        "#D95F02",  # orange
        "#7570B3",  # purple
        "#E7298A",  # pink
        "#66A61E",  # olive
        "#E6AB02",  # mustard
        "#A6761D",  # brown
        "#666666",  # gray
    ],
    palette_sequential=[
        "#fff7ec",
        "#fee8c8",
        "#fdd49e",
        "#fdbb84",
        "#fc8d59",
        "#ef6548",
        "#d7301f",
        "#b30000",
        "#7f0000",
    ],
    background="#ffffff",
    axes_background="#ffffff",
    grid_color="#dddddd",
    grid_style="solid",
    font_family="DejaVu Sans",
    font_monospace="DejaVu Sans Mono",
    font_scale=1.0,
    title_size_factor=1.2,
    line_width=1.8,
    marker_size=5.5,
    colorblind_safe=False,
    high_contrast=False,
)

register_theme(_print_color)
