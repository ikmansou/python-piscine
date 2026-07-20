# Python Module 08 — Environments & Dependency Management

Matrix-themed exercises on professional Python project setup: virtual environments, package managers, and configuration.

## Exercises

| Ex | File | Goal |
|----|------|------|
| 0 | `construct.py` | Detect whether the script runs inside a venv (`sys.prefix`, `VIRTUAL_ENV`) |
| 1 | `loading.py` | Check dependencies with `importlib`, compare pip vs Poetry, run a pandas/numpy/matplotlib analysis |
| 2 | `oracle.py` | Load configuration from `.env` with python-dotenv, mask secrets, dev vs prod modes |

## Concepts covered

- Virtual environments (`venv`) and why isolation matters
- Dependency management: pip + `requirements.txt` vs Poetry + `pyproject.toml`/lock files
- Dynamic imports with `importlib` and graceful handling of missing packages
- Environment variables and `.env` configuration (`os.environ`, python-dotenv)
- Security basics: no hardcoded secrets, masking sensitive values
- First use of third-party libraries: numpy, pandas, matplotlib
