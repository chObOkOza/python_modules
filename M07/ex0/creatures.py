"""Concrete Creature cards, two per family.

Fire family : Flameling (base) -> Pyrodon (evolved)
Water family: Aquabub   (base) -> Torragon (evolved)

This module is never imported by ``ex0/__init__.py``: the package exposes
factories only, so these classes stay reachable through a factory alone.
"""

from .creature import Creature


class Flameling(Creature):
    """Fire-type base Creature."""

    def __init__(self) -> None:
        super().__init__("Flameling", "Fire")

    def attack(self) -> str:
        return f"{self.name} uses Ember!"


class Pyrodon(Creature):
    """Fire/Flying-type evolved Creature."""

    def __init__(self) -> None:
        super().__init__("Pyrodon", "Fire/Flying")

    def attack(self) -> str:
        return f"{self.name} uses Flamethrower!"


class Aquabub(Creature):
    """Water-type base Creature."""

    def __init__(self) -> None:
        super().__init__("Aquabub", "Water")

    def attack(self) -> str:
        return f"{self.name} uses Water Gun!"


class Torragon(Creature):
    """Water-type evolved Creature."""

    def __init__(self) -> None:
        super().__init__("Torragon", "Water")

    def attack(self) -> str:
        return f"{self.name} uses Hydro Pump!"
