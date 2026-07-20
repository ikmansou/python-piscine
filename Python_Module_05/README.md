# Python Module 05 — Abstract Classes & Polymorphic Pipelines

"Code Nexus" project: build a plugin-style data processing system on top of abstract base classes, growing from single processors to a full export pipeline.

## Exercises

| Ex | File | Goal |
|----|------|------|
| 0 | `data_processor.py` | Abstract `DataProcessor` (ABC) with `Numeric`, `Text`, and `Log` implementations |
| 1 | `data_stream.py` | `DataStream` dispatcher that routes mixed data to registered processors |
| 2 | `data_pipeline.py` | Export pipeline with `Protocol`-based CSV/JSON plugins (duck typing) |

## Concepts covered

- Abstract base classes: `abc.ABC` and `@abstractmethod`
- Polymorphism and dynamic dispatch across processor types
- Structural typing with `typing.Protocol` (plugin architecture)
- Runtime type checking with `isinstance()`
- Advanced type hints: `Any`, union types (`int | float`), generics (`list[tuple[int, str]]`)
- Designing extensible, plugin-based systems
