from __future__ import annotations

import importlib

import pytest


def test_import_and_available_themes():
    themeplots = importlib.import_module("themeplots")
    names = themeplots.available_themes()
    assert isinstance(names, list)
    assert len(names) > 0


@pytest.mark.mpl
def test_with_theme_restores_matplotlib_rcparams():
    pytest.importorskip("matplotlib")
    import matplotlib as mpl
    import themeplots

    original_facecolor = mpl.rcParams["figure.facecolor"]

    with themeplots.with_theme("presentation_dark", libraries=["matplotlib"]):
        # Inside context, the facecolor should match the theme background
        theme = themeplots.get_theme("presentation_dark")
        assert mpl.rcParams["figure.facecolor"] == theme.background

    # After context, rcParams should be restored
    assert mpl.rcParams["figure.facecolor"] == original_facecolor


@pytest.mark.plotly
def test_with_theme_restores_plotly_template():
    pytest.importorskip("plotly")
    import plotly.io as pio
    import themeplots

    original_default = pio.templates.default

    with themeplots.with_theme("presentation_dark", libraries=["plotly"]):
        theme = themeplots.get_theme("presentation_dark")
        expected_name = f"themeplots_{theme.name}"
        assert pio.templates.default == expected_name

    # After context, template default should be restored
    assert pio.templates.default == original_default


@pytest.mark.seaborn
def test_with_theme_restores_seaborn_style_and_context():
    pytest.importorskip("seaborn")
    import seaborn as sns
    import themeplots

    # Capture original context/style
    orig_context = sns.plotting_context()
    orig_style = sns.axes_style()

    with themeplots.with_theme("soft_dark", libraries=["seaborn", "matplotlib"]):
        new_context = sns.plotting_context()
        new_style = sns.axes_style()
        # At least one of style or context should change
        assert new_context != orig_context or new_style != orig_style

    # After context, seaborn settings should no longer match the themed values
    restored_context = sns.plotting_context()
    restored_style = sns.axes_style()
    assert restored_context != new_context or restored_style != new_style


@pytest.mark.mpl
def test_pandas_plot_respects_matplotlib_theme_cycle():
    pytest.importorskip("matplotlib")
    pytest.importorskip("pandas")
    import matplotlib as mpl
    import matplotlib.pyplot as plt
    import pandas as pd
    import themeplots

    themeplots.use("colorblind_safe", libraries=["matplotlib"])
    theme = themeplots.get_theme("colorblind_safe")

    df = pd.DataFrame({"x": [1, 2, 3], "y": [3, 1, 4]})
    fig, ax = plt.subplots()
    df.plot(x="x", y="y", ax=ax)

    cycle = mpl.rcParams["axes.prop_cycle"]
    first_color = next(iter(cycle))["color"]
    assert first_color == theme.palette_discrete[0]


def test_register_theme_duplicate_protection():
    import copy
    from themeplots.themes.base import get_theme, register_theme

    base = get_theme("notebook_light")
    dup = copy.deepcopy(base)
    dup.name = base.name  # same name

    with pytest.raises(ValueError):
        register_theme(dup, override=False)

    # Should not raise when override=True
    register_theme(dup, override=True)
