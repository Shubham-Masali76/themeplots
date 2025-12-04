from __future__ import annotations

from dataclasses import dataclass, field
from typing import Dict, Iterable, List, Optional


@dataclass
class Theme:
    """Backend-agnostic description of a visualization theme."""

    name: str
    display_name: str
    category: str  # e.g. "notebook", "presentation", "dashboard", "print"
    tone: str  # e.g. "light", "dark", "bw"

    palette_discrete: List[str] = field(default_factory=list)
    palette_sequential: List[str] = field(default_factory=list)

    background: str = "#ffffff"
    axes_background: str = "#ffffff"
    grid_color: str = "#e0e0e0"
    grid_style: str = "solid"  # could be "solid", "dashed", etc.

    font_family: str = "DejaVu Sans"
    font_monospace: str = "DejaVu Sans Mono"
    font_scale: float = 1.0
    title_size_factor: float = 1.2

    line_width: float = 1.5
    marker_size: float = 6.0

    colorblind_safe: bool = False
    high_contrast: bool = False

    # Extra backend-specific hints (kept generic here)
    extra: Dict[str, object] = field(default_factory=dict)


# Simple in-memory registry of themes by name
_THEMES: Dict[str, Theme] = {}
_current_theme: Optional[Theme] = None


def register_theme(theme: Theme, override: bool = False) -> None:
    key = theme.name.lower()
    if not override and key in _THEMES:
        raise ValueError(f"Theme '{theme.name}' is already registered")
    _THEMES[key] = theme


def get_theme(name: str) -> Theme:
    key = name.lower()
    try:
        return _THEMES[key]
    except KeyError:
        raise KeyError(f"Unknown theme '{name}'. Known themes: {sorted(_THEMES.keys())}") from None


def available_themes(
    *, category: Optional[str] = None, tone: Optional[str] = None, only_names: bool = False
) -> List[Theme] | List[str]:
    items = list(_THEMES.values())
    if category is not None:
        items = [t for t in items if t.category == category]
    if tone is not None:
        items = [t for t in items if t.tone == tone]
    if only_names:
        return [t.name for t in items]
    return items


def set_current_theme(theme: Theme) -> None:
    global _current_theme
    _current_theme = theme


def current_theme() -> Optional[Theme]:
    return _current_theme
