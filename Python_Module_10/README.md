# Python Module 10 — Functional Programming

Magic-themed deep dive into Python's functional side: functions as first-class values, from lambdas to full decorator factories.

## Exercises

| Ex | File | Goal |
|----|------|------|
| 0 | `lambda_spells.py` | Lambdas with `sorted`, `filter`, `map`, `max`/`min` key functions |
| 1 | `higher_magic.py` | Higher-order functions: combine, amplify, and sequence functions |
| 2 | `scope_mysteries.py` | Closures, `nonlocal`, and private state without classes |
| 3 | `functools_artifacts.py` | `functools`: `reduce`, `partial`, `lru_cache`, `singledispatch` |
| 4 | `decorator_mastery.py` | Decorators, decorator factories with args, `functools.wraps`, retry/timer/validator patterns |

## Concepts covered

- Lambda expressions and key functions
- `map`, `filter`, `sorted`, `functools.reduce`
- Higher-order functions (functions returning functions)
- Closures and scope (`nonlocal`, LEGB)
- `functools.partial`, memoization with `lru_cache`, `singledispatch`
- Decorators and parameterized decorator factories, preserving metadata with `@functools.wraps`
- `*args`/`**kwargs` and `Callable` type hints
