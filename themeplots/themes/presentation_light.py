from __future__ import annotations

from .base import Theme, register_theme


_presentation_light = Theme(
    name="presentation_light",
    display_name="Presentation Light",
    category="presentation",
    tone="light",
    palette_discrete=[
        "#1F77B4",
        "#FF7F0E",
        "#2CA02C",
        "#D62728",
        "#9467BD",
        "#8C564B",
        "#E377C2",
        "#7F7F7F",
        "#BCBD22",
        "#17BECF",
    ],
    palette_sequential=[
        "#F7FBFF",
        "#E1EDF8",
        "#C7DBEF",
        "#9ECAE1",
        "#6BAED6",
        "#4292C6",
        "#2171B5",
        "#08519C",
        "#08306B",
    ],
    background="#FFFFFF",
    axes_background="#FFFFFF",
    grid_color="#D0D0D0",
    grid_style="solid",
    font_family="DejaVu Sans",
    font_monospace="DejaVu Sans Mono",
    # Slightly larger fonts for slide readability.
    font_scale=1.3,
    title_size_factor=1.6,
    # Slightly thicker lines and bigger markers than notebook themes.
    line_width=2.8,
    marker_size=9.0,
    colorblind_safe=False,
    high_contrast=True,
)

register_theme(_presentation_light)
