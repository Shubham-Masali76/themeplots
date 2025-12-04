# ThemePlots

ThemePlots is a Python theming framework that applies cohesive, beautiful visualization themes across **Matplotlib**, **Seaborn**, **Plotly**, and **pandas** `.plot()`.

It gives you multiple situation-optimized themes (notebook, presentation, dashboard, print, accessibility) and applies them consistently across libraries with **one line of code**.

## Features
- Multiple specialized theme modes: notebook (light/dark), including an eye-comfort `soft_dark` theme, presentation (light/dark), dashboards, print (BW + color), accessibility (colorblind-safe, high-contrast).
- Consistent look-and-feel across Matplotlib, Seaborn, Plotly, and pandas `.plot()`.
- Simple API: `themeplots.use("presentation_dark")` or `with themeplots.with_theme("notebook_light"):`.
- Extensible: define and register your own themes with the same `Theme` model.

## Installation

Once published on PyPI:

```bash
pip install themeplots
```

For local development (from the project root):

```bash
pip install .
```

## Quickstart

```python
import themeplots
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# See the available themes
print(themeplots.available_themes())

# Recommended defaults:
# - notebook_light / soft_dark for day-to-day work
# - presentation_light / presentation_dark for slides

themeplots.use("soft_dark")  # eye-comfort dark theme

# Matplotlib example
fig, ax = plt.subplots()
ax.plot([1, 2, 3], [3, 1, 4])
ax.set_title("Matplotlib with ThemePlots")
plt.show()

# Seaborn example (builds on Matplotlib)
tips = sns.load_dataset("tips")
sns.boxplot(data=tips, x="day", y="total_bill")
plt.show()

# Plotly example
df = px.data.iris()
fig = px.scatter(df, x="sepal_width", y="sepal_length", color="species")
fig.show()

# Or temporarily within a block
with themeplots.with_theme("notebook_light"):
    fig, ax = plt.subplots()
    ax.bar([1, 2, 3], [5, 2, 4])
    ax.set_title("Temporary theme")
    plt.show()
```

## Defining your own theme

You can clone and customize any built-in theme:

```python
from copy import deepcopy

import themeplots
from themeplots.themes.base import Theme

base = themeplots.get_theme("presentation_dark")
custom = deepcopy(base)
custom.name = "my_presentation_dark_variant"
custom.display_name = "My Presentation Dark Variant"
custom.palette_discrete = ["#FF0000", "#00FF00", "#0000FF"]

themeplots.register_theme(custom)

themeplots.use("my_presentation_dark_variant")
```

## Examples

See the `examples/` directory for:

- `matplotlib_examples.py` – multiple chart types (line, scatter, bar, hist, box, violin) across themes.
- `seaborn_examples.py` – categorical and statistical plots across themes.
- `plotly_examples.py` – interactive plots across themes.
- `custom_theme_example.py` – how to define and register your own theme.

## Status

Early 0.x release. API and visuals may change as themes are refined.
