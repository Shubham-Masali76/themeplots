from __future__ import annotations

from .base import Theme, register_theme


_print_bw = Theme(
    name="print_bw",
    display_name="Print Black & White",
    category="print",
    tone="bw",
    palette_discrete=[
        "#000000",
        "#555555",
        "#aaaaaa",
    ],
    palette_sequential=[
        "#ffffff",
        "#f0f0f0",
        "#d9d9d9",
        "#bdbdbd",
        "#969696",
        "#737373",
        "#525252",
        "#252525",
        "#000000",
    ],
    background="#ffffff",
    axes_background="#ffffff",
    grid_color="#d0d0d0",
    grid_style="dashed",
    font_family="DejaVu Sans",
    font_monospace="DejaVu Sans Mono",
    font_scale=1.0,
    title_size_factor=1.2,
    line_width=1.5,
    marker_size=5.0,
    colorblind_safe=True,
    high_contrast=True,
)

register_theme(_print_bw)
