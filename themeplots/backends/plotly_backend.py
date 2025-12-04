from __future__ import annotations

from typing import Optional

from ..themes import Theme


_prev_default_template: Optional[str] = None


def is_available() -> bool:
    try:
        import plotly  # noqa: F401
    except Exception:
        return False
    return True


def apply_theme(theme: Theme) -> None:
    """Apply *theme* as a Plotly template and set it as default.

    This configures background colors, font, and colorway so it works well for
    line, scatter, bar, box, violin, etc.
    """

    if not is_available():
        return

    import plotly.graph_objects as go
    import plotly.io as pio

    global _prev_default_template
    if _prev_default_template is None:
        _prev_default_template = pio.templates.default

    colorway = theme.palette_discrete or None

    layout = dict(
        paper_bgcolor=theme.background,
        plot_bgcolor=theme.axes_background,
        font=dict(family=theme.font_family, size=14 * theme.font_scale),
    )

    if colorway is not None:
        layout["colorway"] = colorway

    template_name = f"themeplots_{theme.name}"
    template = go.layout.Template(layout=layout)

    pio.templates[template_name] = template
    pio.templates.default = template_name


def restore_previous() -> None:
    if not is_available():
        return

    import plotly.io as pio

    global _prev_default_template
    if _prev_default_template is not None:
        pio.templates.default = _prev_default_template
        _prev_default_template = None
