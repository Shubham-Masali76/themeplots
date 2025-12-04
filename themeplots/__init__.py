"""ThemePlots: unified theming for Matplotlib, Seaborn, Plotly, and pandas plots."""

from .api import (
    use,
    with_theme,
    available_themes,
    register_theme,
    get_theme,
    current_theme,
)

__all__ = [
    "use",
    "with_theme",
    "available_themes",
    "register_theme",
    "get_theme",
    "current_theme",
]
