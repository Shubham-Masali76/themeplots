from __future__ import annotations

from .base import Theme, register_theme


_soft_dark = Theme(
    name="soft_dark",
    display_name="Soft Dark",
    category="notebook",
    tone="dark",
    # A muted, warm-ish palette intended for long sessions.
    palette_discrete=[
        "#93C5FD",  # soft blue
        "#FCA5A5",  # soft red
        "#FBBF77",  # soft orange
        "#A5B4FC",  # soft indigo
        "#6EE7B7",  # soft teal/green
        "#F9A8D4",  # soft pink
        "#C4B5FD",  # soft violet
        "#FDE68A",  # soft yellow
    ],
    palette_sequential=[
        "#020617",
        "#101827",
        "#111827",
        "#182235",
        "#1F2937",
        "#293549",
        "#374151",
        "#4B5563",
        "#6B7280",
    ],
    # Slightly warmer/dimmer than pure navy to reduce eye strain.
    background="#050713",
    axes_background="#050713",
    grid_color="#1F2937",
    grid_style="solid",
    font_family="DejaVu Sans",
    font_monospace="DejaVu Sans Mono",
    font_scale=1.0,
    title_size_factor=1.25,
    line_width=2.0,
    marker_size=7.0,
    colorblind_safe=False,
    high_contrast=False,
)

register_theme(_soft_dark)
