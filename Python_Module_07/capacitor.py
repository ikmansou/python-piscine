from ex0.factories import CreatureFactory
from ex0.creature import Creature
from ex1 import HealingCreatureFactory, TransformCreatureFactory
from ex1.capabilities import HealCapability, TransformCapability


def test_healing_factory(factory: CreatureFactory) -> None:
    print("Testing Creature with healing capability")
    base: Creature = factory.create_base()
    evolved: Creature = factory.create_evolved()
    print("base:")
    print(base.describe())
    print(base.attack())
    assert isinstance(base, HealCapability)
    print(base.heal())
    print("evolved:")
    print(evolved.describe())
    print(evolved.attack())
    assert isinstance(evolved, HealCapability)
    print(evolved.heal())


def test_transform_factory(factory: CreatureFactory) -> None:
    print("Testing Creature with transform capability")
    base: Creature = factory.create_base()
    evolved: Creature = factory.create_evolved()
    print("base:")
    print(base.describe())
    print(base.attack())
    assert isinstance(base, TransformCapability)
    print(base.transform())
    print(base.attack())
    print(base.revert())
    print("evolved:")
    print(evolved.describe())
    print(evolved.attack())
    assert isinstance(evolved, TransformCapability)
    print(evolved.transform())
    print(evolved.attack())
    print(evolved.revert())


if __name__ == "__main__":
    heal_factory = HealingCreatureFactory()
    transform_factory = TransformCreatureFactory()
    test_healing_factory(heal_factory)
    test_transform_factory(transform_factory)
