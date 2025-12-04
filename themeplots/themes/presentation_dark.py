from __future__ import annotations

from .base import Theme, register_theme


_presentation_dark = Theme(
    name="presentation_dark",
    display_name="Presentation Dark",
    category="presentation",
    tone="dark",
    # Bright, high-contrast accents chosen to pop on dark projectors.
    palette_discrete=[
        "#4ADE80",  # green
        "#60A5FA",  # blue
        "#FBBF24",  # amber
        "#F97316",  # orange
        "#F472B6",  # pink
        "#A78BFA",  # violet
        "#2DD4BF",  # teal
        "#FACC15",  # yellow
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
    # Very dark navy background for deep contrast on projectors.
    background="#020617",
    axes_background="#020617",
    # Slightly brighter grid so it is visible but not dominant.
    grid_color="#374151",
    grid_style="solid",
    font_family="DejaVu Sans",
    font_monospace="DejaVu Sans Mono",
    # Larger base font for room viewing.
    font_scale=1.35,
    title_size_factor=1.6,
    # Thicker lines and larger markers for visibility at a distance.
    line_width=3.0,
    marker_size=10.0,
    colorblind_safe=False,
    high_contrast=True,
)

register_theme(_presentation_dark)
