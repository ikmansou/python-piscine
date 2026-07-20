# Python Piscine

An intensive, exercise-driven journey through Python — 11 modules going from "Hello, World" to design patterns, data validation, and functional programming. Each module is a self-contained project with its own subject, exercises, and README detailing what it covers.

The piscine format is learning by doing: every concept is introduced through a themed mini-project (a garden simulator, a game inventory, a creature-battle tournament, a space mission validator...) rather than isolated tutorials. Later modules build directly on earlier ones, so the code evolves from single-function scripts to multi-package architectures.

## Modules

| Module | Topic | Key concepts |
|--------|-------|--------------|
| [00](Python_Module_00) | Python Basics | functions, `input()`, conditionals, recursion |
| [01](Python_Module_01) | Object-Oriented Programming | classes, `__init__`, encapsulation, inheritance, polymorphism |
| [02](Python_Module_02) | Exceptions & Error Handling | `try`/`except`/`finally`, `raise`, custom exception hierarchies |
| [03](Python_Module_03) | Data Structures & CLI Args | lists, tuples, sets, dicts, comprehensions, generators, `sys.argv` |
| [04](Python_Module_04) | File Handling & I/O Streams | `open()`, `with`, stdin/stdout/stderr, safe cleanup |
| [05](Python_Module_05) | Abstract Classes & Pipelines | `abc.ABC`, `@abstractmethod`, `Protocol`, plugin architecture |
| [06](Python_Module_06) | Modules, Packages & Imports | packages, `__init__.py`, `__all__`, relative imports |
| [07](Python_Module_07) | Design Patterns & Advanced OOP | Factory, Strategy, mixins, multiple inheritance |
| [08](Python_Module_08) | Environments & Dependencies | `venv`, pip vs Poetry, `.env` config, numpy/pandas/matplotlib |
| [09](Python_Module_09) | Data Validation with Pydantic | `BaseModel`, `Field`, enums, model validators, nested models |
| [10](Python_Module_10) | Functional Programming | lambdas, closures, `functools`, decorators |

## Learning path

The modules follow a deliberate progression:

**Foundations (00–02).** Core syntax first: functions, input/output, conditionals, and loops in Module 00; then object-oriented thinking in Module 01, moving from a first class to inheritance trees with encapsulation and validation; then Module 02 makes programs robust with exception handling, from a first `try`/`except` to custom exception hierarchies with guaranteed cleanup.

**Working with data (03–04).** Module 03 covers Python's core data structures — lists, tuples, sets, and dictionaries — along with comprehensions, generators, and command-line argument parsing. Module 04 brings in persistence: reading and writing files, managing standard streams, and the `with` statement for safe resource handling.

**Architecture (05–07).** These modules shift from writing code to designing it. Module 05 builds a plugin-based data pipeline on abstract base classes and structural typing with `Protocol`. Module 06 dissects Python's import system by constructing a real package with sub-packages and a curated public API. Module 07 applies classic design patterns — Factory, Strategy, and capability mixins — in a creature-battle tournament.

**Professional practice (08–10).** Module 08 covers the tooling real projects need: virtual environments, pip vs Poetry, `.env` configuration, and first steps with numpy, pandas, and matplotlib. Module 09 introduces declarative data validation with Pydantic, from field constraints to cross-field business rules on nested models. Module 10 closes with functional programming: lambdas, closures, higher-order functions, `functools`, and decorator factories.

## Running the exercises

Every exercise is a standalone script — no setup needed for most modules:

```bash
cd Python_Module_03/ex1
python3 ft_score_analytics.py 42 87 156
```

Two exceptions: Module 08 expects a virtual environment with `pandas`, `numpy`, and `matplotlib` installed (that's the point of the module), and Module 09 requires `pydantic`:

```bash
python3 -m venv venv && source venv/bin/activate
pip install pandas numpy matplotlib pydantic
```

## Code standards

All code follows the constraints enforced during the piscine:

- **PEP 8 compliant** — checked with `flake8`
- **Type-hinted** — function signatures carry parameter and return annotations throughout
- **No unhandled crashes** — user input and file access are validated defensively
- **Standard library first** — third-party packages appear only where the module teaches them (08–09)

## Skills demonstrated

- Writing clean, typed, PEP 8-compliant Python
- OOP from first classes to abstract base classes and design patterns
- Defensive programming: validation, exceptions, safe resource handling
- Functional techniques: higher-order functions, closures, decorators
- Real-world tooling: virtual environments, dependency management, third-party libraries
- Structuring code into modules and packages with clean public APIs
