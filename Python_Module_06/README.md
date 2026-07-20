# Python Module 06 — Modules, Packages & Imports

Alchemy-themed exploration of Python's import system: from importing a single file to building a full package with sub-packages and a curated public API.

## Structure

- `ft_alembic_*.py` — import a simple local module (`elements.py`) in every possible way: `import x`, `from x import y`, aliases with `as`, and package-level imports
- `ft_distillation_*.py` — import functions from a module inside the `alchemy` package
- `ft_transmutation_*.py` — import from the nested sub-package `alchemy.transmutation`
- `ft_kaboom_*.py` — import side effects and import-time exceptions
- `alchemy/` — a real package with `__init__.py`, sub-packages (`grimoire`, `transmutation`), and `__all__` defining its public API

## Concepts covered

- Modules vs packages, and the role of `__init__.py`
- Import styles: `import module`, `from module import name`, `import ... as alias`
- Relative imports (`from .elements import ...`) inside a package
- Controlling the public API with `__all__` and re-exports
- Nested sub-packages and dotted import paths
- Import-time code execution and its pitfalls
