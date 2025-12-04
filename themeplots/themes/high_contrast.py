from __future__ import annotations

from .base import Theme, register_theme


_high_contrast = Theme(
    name="high_contrast",
    display_name="High Contrast",
    category="accessibility",
    tone="light",
    palette_discrete=[
        "#000000",
        "#E41A1C",
        "#377EB8",
        "#4DAF4A",
        "#984EA3",
        "#FF7F00",
        "#A65628",
        "#F781BF",
        "#999999",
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
    grid_color="#b0b0b0",
    grid_style="solid",
    font_family="DejaVu Sans",
    font_monospace="DejaVu Sans Mono",
    font_scale=1.1,
    title_size_factor=1.3,
    line_width=2.2,
    marker_size=7.0,
    colorblind_safe=True,
    high_contrast=True,
)

register_theme(_high_contrast)
