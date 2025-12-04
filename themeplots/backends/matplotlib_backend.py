from __future__ import annotations

from typing import Optional

from ..themes import Theme


_prev_rcparams: Optional[dict] = None


def is_available() -> bool:
    try:
        import matplotlib  # noqa: F401
    except Exception:
        return False
    return True


def apply_theme(theme: Theme) -> None:
    """Apply *theme* to Matplotlib rcParams.

    This configures figure/axes backgrounds, grid, fonts, line width, markers, and
    color cycle so that most plot types (line, scatter, bar, box, violin, etc.)
    are styled consistently.
    """

    if not is_available():
        return

    from cycler import cycler
    import matplotlib as mpl

    global _prev_rcparams
    if _prev_rcparams is None:
        _prev_rcparams = mpl.rcParams.copy()

    mpl.rcParams.update(
        {
            # Backgrounds
            "figure.facecolor": theme.background,
            "axes.facecolor": theme.axes_background,
            # Grid
            "axes.grid": True,
            "grid.color": theme.grid_color,
            "grid.linestyle": "-" if theme.grid_style == "solid" else "--",
            # Lines / markers
            "lines.linewidth": theme.line_width,
            "lines.markersize": theme.marker_size,
            # Fonts
            "font.family": theme.font_family,
            "font.size": 10 * theme.font_scale,
            "axes.titlesize": 10 * theme.font_scale * theme.title_size_factor,
            "axes.labelsize": 10 * theme.font_scale,
            "xtick.labelsize": 9 * theme.font_scale,
            "ytick.labelsize": 9 * theme.font_scale,
        }
    )

    if theme.palette_discrete:
        mpl.rcParams["axes.prop_cycle"] = cycler("color", theme.palette_discrete)


def restore_previous() -> None:
    if not is_available():
        return

    import matplotlib as mpl

    global _prev_rcparams
    if _prev_rcparams is not None:
        mpl.rcParams.update(_prev_rcparams)
        _prev_rcparams = None
