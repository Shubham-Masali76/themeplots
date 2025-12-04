from __future__ import annotations

from typing import Optional

from ..themes import Theme


_prev_state: dict | None = None


def is_available() -> bool:
    try:
        import seaborn  # noqa: F401
    except Exception:
        return False
    return True


def apply_theme(theme: Theme) -> None:
    """Apply *theme* to Seaborn via ``set_theme``.

    This complements the Matplotlib backend by choosing a suitable context and
    style for the theme category/tone.
    """

    if not is_available():
        return

    import seaborn as sns

    global _prev_state
    if _prev_state is None:
        _prev_state = {
            "context": sns.plotting_context(),
            "style": sns.axes_style(),
        }

    if theme.category in {"presentation", "dashboard"}:
        context = "talk"
    elif theme.category == "print":
        context = "paper"
    else:
        context = "notebook"

    if theme.tone == "dark":
        style = "darkgrid"
    else:
        style = "whitegrid"

    kwargs = {"context": context, "style": style}
    if theme.palette_discrete:
        kwargs["palette"] = theme.palette_discrete

    sns.set_theme(**kwargs)


def restore_previous() -> None:
    if not is_available() or _prev_state is None:
        return

    import seaborn as sns

    sns.set_theme(context=_prev_state["context"], style=_prev_state["style"])
