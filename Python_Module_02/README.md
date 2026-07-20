# Python Module 02 — Exceptions & Error Handling

Making programs crash-proof: catching, raising, and designing exceptions, themed around a garden monitoring system.

## Exercises

| Ex | File | Goal |
|----|------|------|
| 0 | `ft_first_exception.py` | First `try`/`except` — survive invalid input |
| 1 | `ft_raise_exception.py` | `raise` exceptions when validation fails |
| 2 | `ft_different_errors.py` | Catch specific types: `ValueError`, `ZeroDivisionError`, `FileNotFoundError`, `TypeError` |
| 3 | `ft_custom_errors.py` | Custom exception hierarchy (`GardenError` → `PlantError`, `WaterError`) |
| 4 | `ft_finally_block.py` | Guaranteed cleanup with `finally` |

## Concepts covered

- `try` / `except` / `finally` blocks
- Raising exceptions with `raise`
- Catching specific vs generic exception types, and multiple types at once
- Custom exception classes and exception inheritance (catching by parent class)
- Defensive programming: validate input, fail gracefully, always clean up
