# Python Module 07 — Design Patterns & Advanced OOP

Creature-battle project applying classic design patterns: factories build creatures, capability mixins add powers, and interchangeable strategies drive a tournament.

## Structure

- `ex0/` — abstract `Creature` (ABC) + **Factory pattern** (`CreatureFactory`, `FlameFactory`, `AquaFactory`); tested by `battle.py`
- `ex1/` — **Mixin/interface pattern**: `HealCapability` and `TransformCapability` combined with `Creature` via multiple inheritance; tested by `capacitor.py`
- `ex2/` — **Strategy pattern**: `Normal`, `Aggressive`, `Defensive` battle strategies validated against creature capabilities; tested by `tournament.py`

## Concepts covered

- Abstract base classes and abstract methods (`abc`)
- Factory pattern for object creation
- Multiple inheritance and capability mixins
- Strategy pattern (interchangeable behaviors)
- Capability checking with `isinstance()` against ABCs
- Packages as exercise units (`__init__.py` exports, private `_creatures.py` modules)
- Type hints with `Callable`, `List`, `Tuple`
