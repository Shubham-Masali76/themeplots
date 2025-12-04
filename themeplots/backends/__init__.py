"""Backend adapters for applying ThemePlots themes to different libraries."""

from typing import Iterable, Optional

from ..themes import Theme

from . import matplotlib_backend
from . import seaborn_backend
from . import plotly_backend


_BACKENDS = {
    "matplotlib": matplotlib_backend,
    "seaborn": seaborn_backend,
    "plotly": plotly_backend,
}


def _normalize_libraries(libraries: Optional[Iterable[str]]) -> list[str]:
    if libraries is None:
        return list(_BACKENDS.keys())
    return [name.lower() for name in libraries]


def apply_theme_to_backends(theme: Theme, libraries: Optional[Iterable[str]] = None) -> None:
    """Apply *theme* to the selected backends.

    If *libraries* is None, try all known backends that are importable.
    """

    names = _normalize_libraries(libraries)
    for name in names:
        backend = _BACKENDS.get(name)
        if backend is None:
            continue
        backend.apply_theme(theme)


def restore_backends(libraries: Optional[Iterable[str]] = None) -> None:
    """Ask selected backends to restore their previous state, if any."""

    names = _normalize_libraries(libraries)
    for name in names:
        backend = _BACKENDS.get(name)
        if backend is None:
            continue
        restore = getattr(backend, "restore_previous", None)
        if restore is not None:
            restore()


def get_available_backends() -> list[str]:
    return [name for name, mod in _BACKENDS.items() if mod.is_available()]


__all__ = ["apply_theme_to_backends", "restore_backends", "get_available_backends"]
