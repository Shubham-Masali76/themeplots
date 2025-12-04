from __future__ import annotations

from .base import Theme, register_theme


_dashboard_light = Theme(
    name="dashboard_light",
    display_name="Dashboard Light",
    category="dashboard",
    tone="light",
    palette_discrete=[
        "#2563EB",  # blue
        "#16A34A",  # green
        "#F97316",  # orange
        "#DC2626",  # red
        "#7C3AED",  # violet
        "#0D9488",  # teal
        "#CA8A04",  # yellow
        "#6B7280",  # gray
    ],
    palette_sequential=[
        "#F9FAFB",
        "#E5E7EB",
        "#D1D5DB",
        "#9CA3AF",
        "#6B7280",
        "#4B5563",
        "#374151",
        "#1F2937",
        "#111827",
    ],
    background="#F9FAFB",
    axes_background="#FFFFFF",
    grid_color="#E5E7EB",
    grid_style="solid",
    font_family="DejaVu Sans",
    font_monospace="DejaVu Sans Mono",
    font_scale=1.0,
    title_size_factor=1.2,
    line_width=2.0,
    marker_size=6.5,
    colorblind_safe=False,
    high_contrast=False,
)

register_theme(_dashboard_light)
