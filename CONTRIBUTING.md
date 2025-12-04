# Contributing to ThemePlots

Thanks for your interest in improving ThemePlots! This project aims to provide beautiful, cross-library themes for Matplotlib, Seaborn, Plotly, and pandas.

## Development setup

1. Clone the repository.
2. Install the project in editable mode with development dependencies:

   ```bash
   python -m pip install -e .[dev]
   ```

3. Run the test suite to make sure everything is working:

   ```bash
   python -m pytest
   ```

## Project structure

- `themeplots/` – main package
  - `api.py` – public API (`use`, `with_theme`, etc.).
  - `themes/` – theme model and built-in themes.
  - `backends/` – adapters for Matplotlib, Seaborn, Plotly.
- `examples/` – example scripts showing usage.
- `tests/` – pytest-based test suite.

## Coding guidelines

- Follow the existing code style and structure.
- Prefer small, focused changes with clear commit messages.
- Add or update tests when you change behavior.

## Running tests

Use pytest from the project root:

```bash
python -m pytest
```

You can run a single test file or test function with:

```bash
python -m pytest tests/test_themeplots_basic.py -k some_name
```

## Proposing changes

1. Open an issue describing the problem or feature.
2. Fork the repository and create a feature branch.
3. Make your changes and add tests.
4. Open a pull request linking to the issue.

## Reporting bugs

Please include:

- Python version
- ThemePlots version
- A minimal code example that reproduces the issue
- Backend(s) involved (Matplotlib, Seaborn, Plotly)

This helps maintainers reproduce and fix problems quickly.
