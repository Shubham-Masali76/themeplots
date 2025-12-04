from __future__ import annotations

from .base import Theme, register_theme


_dashboard_dark = Theme(
    name="dashboard_dark",
    display_name="Dashboard Dark",
    category="dashboard",
    tone="dark",
    palette_discrete=[
        "#38BDF8",  # sky blue
        "#4ADE80",  # green
        "#F97316",  # orange
        "#FACC15",  # yellow
        "#A855F7",  # purple
        "#22D3EE",  # cyan
        "#FB7185",  # rose
        "#FBBF24",  # amber
    ],
    palette_sequential=[
        "#020617",
        "#0B1120",
        "#111827",
        "#1F2937",
        "#374151",
        "#4B5563",
        "#6B7280",
        "#9CA3AF",
        "#E5E7EB",
    ],
    background="#020617",
    axes_background="#020617",
    grid_color="#1F2937",
    grid_style="solid",
    font_family="DejaVu Sans",
    font_monospace="DejaVu Sans Mono",
    font_scale=1.0,
    title_size_factor=1.25,
    line_width=2.0,
    marker_size=6.5,
    colorblind_safe=False,
    high_contrast=True,
)

register_theme(_dashboard_dark)
