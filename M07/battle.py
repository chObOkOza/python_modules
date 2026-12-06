"""Test scenario for the ex0 package.

Run from the M07 directory:  python3 battle.py
"""

from ex0 import AquaFactory, CreatureFactory, FlameFactory


def test_factory(factory: CreatureFactory) -> None:
    """Describe then use both stages of one family."""
    print("Testing factory")
    base = factory.create_base()
    evolved = factory.create_evolved()
    print(base.describe())
    print(base.attack())
    print(evolved.describe())
    print(evolved.attack())


def test_battle(first: CreatureFactory, second: CreatureFactory) -> None:
    """Make the two base Creatures fight."""
    print("Testing battle")
    left = first.create_base()
    right = second.create_base()
    print(left.describe())
    print("vs.")
    print(right.describe())
    print("fight!")
    print(left.attack())
    print(right.attack())


def main() -> None:
    """Run the three scenarios in the order shown in the subject."""
    flame = FlameFactory()
    aqua = AquaFactory()
    test_factory(flame)
    print()
    test_factory(aqua)
    print()
    test_battle(flame, aqua)


if __name__ == "__main__":
    main()
