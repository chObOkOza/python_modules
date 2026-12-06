"""Factories producing whole Creature families."""

from abc import ABC, abstractmethod

from .creature import Creature
from .creatures import Aquabub, Flameling, Pyrodon, Torragon


class CreatureFactory(ABC):
    """Create both stages of one Creature family."""

    @abstractmethod
    def create_base(self) -> Creature:
        """Return the base Creature of the family."""
        ...

    @abstractmethod
    def create_evolved(self) -> Creature:
        """Return the evolved Creature of the family."""
        ...


class FlameFactory(CreatureFactory):
    """Fire family: Flameling -> Pyrodon."""

    def create_base(self) -> Creature:
        return Flameling()

    def create_evolved(self) -> Creature:
        return Pyrodon()


class AquaFactory(CreatureFactory):
    """Water family: Aquabub -> Torragon."""

    def create_base(self) -> Creature:
        return Aquabub()

    def create_evolved(self) -> Creature:
        return Torragon()
