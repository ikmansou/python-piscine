# Python Module 09 — Data Validation with Pydantic

Space-themed exercises on declarative data validation using Pydantic models, from simple field constraints to cross-field business rules and nested models.

## Exercises

| Ex | File | Goal |
|----|------|------|
| 0 | `space_station.py` | `BaseModel` with `Field` constraints (min/max length, numeric ranges, defaults, `Optional`) |
| 1 | `alien_contact.py` | Enums as field types + `@model_validator` for cross-field business rules |
| 2 | `space_crew.py` | Nested models (`SpaceMission` containing a list of `CrewMember`) with collection-level validation |

## Concepts covered

- Pydantic `BaseModel`, `Field()` constraints, and default values
- Catching and reading `ValidationError`
- `str`-based `Enum` classes for constrained choices
- Custom validators with `@model_validator(mode="after")`
- Nested and list-of-model validation
- Type hints with `Optional`, `List`, and `datetime` parsing
