import functools
import operator
from collections.abc import Callable
from typing import Any


def spell_reducer(spells: list[int], operation: str) -> int:
    """Reduce a list of spell powers using the specified operation."""
    if not spells:
        return 0

    operations: dict[str, Callable[[int, int], int]] = {
        'add': operator.add,
        'multiply': operator.mul,
        'max': max,
        'min': min,
    }

    if operation not in operations:
        raise ValueError(f"Unknown operation: '{operation}'")

    return functools.reduce(operations[operation], spells)


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    """
    Create three specialized versions of base_enchantment.

    Each version pre-fills power=50 and a specific element.
    """
    return {
        'fire': functools.partial(
            base_enchantment,
            power=50,
            element='fire',
        ),
        'ice': functools.partial(
            base_enchantment,
            power=50,
            element='ice',
        ),
        'lightning': functools.partial(
            base_enchantment,
            power=50,
            element='lightning',
        ),
    }


@functools.lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    """Return the nth Fibonacci number using lru_cache."""
    if n < 0:
        raise ValueError("n must be a non-negative integer")

    if n <= 1:
        return n

    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    """Create and return a singledispatch spell casting function."""

    @functools.singledispatch
    def cast(spell: Any) -> str:
        return "Unknown spell type"

    @cast.register(int)
    def _(spell: int) -> str:
        return f"Damage spell: {spell} damage"

    @cast.register(str)
    def _(spell: str) -> str:
        return f"Enchantment: {spell}"

    @cast.register(list)
    def _(spell: list[Any]) -> str:
        return f"Multi-cast: {len(spell)} spells"

    return cast


if __name__ == "__main__":
    spells = [10, 20, 30, 40]

    print("Testing spell reducer...")
    print(f"Sum: {spell_reducer(spells, 'add')}")
    print(f"Product: {spell_reducer(spells, 'multiply')}")
    print(f"Max: {spell_reducer(spells, 'max')}")
    print(f"Min: {spell_reducer(spells, 'min')}")

    print("\nTesting partial enchanter...")

    def base_enchantment(power: int, element: str, target: str) -> str:
        element_name = element.capitalize()
        return f"{element_name} enchantment ({power} power) on {target}"

    enchanters = partial_enchanter(base_enchantment)

    print(enchanters['fire'](target='Sword'))
    print(enchanters['ice'](target='Shield'))

    lightning_spell = enchanters['lightning'](target='Bow')
    print(lightning_spell)

    print("\nTesting memoized fibonacci...")
    print(f"Fib(0): {memoized_fibonacci(0)}")
    print(f"Fib(1): {memoized_fibonacci(1)}")
    print(f"Fib(10): {memoized_fibonacci(10)}")
    print(f"Fib(15): {memoized_fibonacci(15)}")

    print("\nTesting spell dispatcher...")
    cast = spell_dispatcher()

    print(cast(42))
    print(cast("fireball"))
    print(cast(["bolt", "shield", "heal"]))
    print(cast(3.14))
