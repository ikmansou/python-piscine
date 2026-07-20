from collections.abc import Callable


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    """Return a spell that calls both spells and returns both results."""
    def combined(target: str, power: int) -> tuple:
        return (spell1(target, power), spell2(target, power))

    return combined


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    """Return a spell where power is multiplied before casting."""
    def amplified(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)

    return amplified


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    """Return a spell that casts only if the condition is True."""
    def conditional(target: str, power: int) -> str:
        if condition(target, power):
            return spell(target, power)
        return "Spell fizzled"

    return conditional


def spell_sequence(spells: list[Callable]) -> Callable:
    """Return a spell that casts all spells and returns all results."""
    def sequence(target: str, power: int) -> list:
        return [spell(target, power) for spell in spells]

    return sequence


# --- Demo spells ---

def fireball(target: str, power: int) -> str:
    return f"Fireball hits {target} for {power} damage"


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def ice_lance(target: str, power: int) -> str:
    return f"Ice Lance pierces {target} for {power} frost damage"


if __name__ == "__main__":
    print("Testing spell combiner...")
    combined = spell_combiner(fireball, heal)
    result = combined("Dragon", 10)
    print(f"Combined spell result: {result[0]}, {result[1]}")

    print("\nTesting power amplifier...")
    mega_fireball = power_amplifier(fireball, 3)
    original = fireball("Goblin", 10)
    amplified = mega_fireball("Goblin", 10)
    print(f"Original: {original}")
    print(f"Amplified: {amplified}")

    print("\nTesting conditional caster...")
    high_power_only = conditional_caster(
        lambda target, power: power >= 50,
        fireball,
    )
    print(high_power_only("Orc", 30))
    print(high_power_only("Orc", 60))

    print("\nTesting spell sequence...")
    sequence = spell_sequence([fireball, heal, ice_lance])
    results = sequence("Boss", 25)
    for result in results:
        print(f"  {result}")
