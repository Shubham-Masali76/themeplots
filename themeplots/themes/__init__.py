"""Built-in themes and theme registry for ThemePlots."""

from .base import Theme, register_theme, get_theme, available_themes, current_theme

# Import concrete themes so they register themselves on import.
from . import notebook_light  # noqa: F401
from . import notebook_dark  # noqa: F401
from . import presentation_light  # noqa: F401
from . import presentation_dark  # noqa: F401
from . import dashboard_light  # noqa: F401
from . import dashboard_dark  # noqa: F401
from . import print_bw  # noqa: F401
from . import print_color  # noqa: F401
from . import colorblind_safe  # noqa: F401
from . import high_contrast  # noqa: F401
from . import soft_dark  # noqa: F401

__all__ = [
    "Theme",
    "register_theme",
    "get_theme",
    "available_themes",
    "current_theme",
]
