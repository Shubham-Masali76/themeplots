from __future__ import annotations

from contextlib import ContextDecorator
from typing import Iterable, Optional, Union

from .themes import Theme, available_themes as _available_themes
from .themes import current_theme as _current_theme
from .themes import get_theme as _get_theme
from .themes import register_theme as _register_theme
from .themes.base import set_current_theme as _set_current_theme
from .backends import apply_theme_to_backends, restore_backends


ThemeLike = Union[str, Theme]


def _resolve_theme(theme: ThemeLike) -> Theme:
    if isinstance(theme, Theme):
        return theme
    return _get_theme(theme)


def use(theme: ThemeLike, libraries: Optional[Iterable[str]] = None) -> Theme:
    """Activate *theme* globally across the selected libraries.

    Returns the resolved :class:`Theme` instance.
    """

    resolved = _resolve_theme(theme)
    _set_current_theme(resolved)
    apply_theme_to_backends(resolved, libraries=libraries)
    return resolved


class _ThemeContext(ContextDecorator):
    def __init__(self, theme: ThemeLike, libraries: Optional[Iterable[str]] = None):
        self._theme_like = theme
        self._libraries = tuple(libraries) if libraries is not None else None
        self._prev_theme = _current_theme()

    def __enter__(self):
        use(self._theme_like, libraries=self._libraries)
        return _current_theme()

    def __exit__(self, exc_type, exc, tb):
        # Restore backend-level state first (rcParams, templates, etc.)
        restore_backends(libraries=self._libraries)
        # Then restore the previous logical Theme, if any.
        if self._prev_theme is not None:
            _set_current_theme(self._prev_theme)
        return False


def with_theme(theme: ThemeLike, libraries: Optional[Iterable[str]] = None) -> _ThemeContext:
    """Return a context manager that temporarily activates *theme*.

    Example::

        with themeplots.with_theme("presentation_dark"):
            ...  # plotting code
    """

    return _ThemeContext(theme, libraries=libraries)


def available_themes(category: Optional[str] = None, tone: Optional[str] = None) -> list[str]:
    """Return a list of known theme names, optionally filtered."""

    return list(_available_themes(category=category, tone=tone, only_names=True))


def register_theme(theme: Theme, override: bool = False) -> None:
    """Register a new :class:`Theme`.

    Users can clone an existing theme, tweak it, and register it under a new name.
    """

    _register_theme(theme, override=override)


def get_theme(name: str) -> Theme:
    return _get_theme(name)


def current_theme() -> Optional[Theme]:
    return _current_theme()
