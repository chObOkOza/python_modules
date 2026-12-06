"""Abstract base class shared by every Creature card."""

from abc import ABC, abstractmethod


class Creature(ABC):
    """Hold a card's identity and define what every card must do."""

    def __init__(self, name: str, creature_type: str) -> None:
        self.name = name
        self.type = creature_type

    @abstractmethod
    def attack(self) -> str:
        """Return the message produced by this Creature's attack."""
        ...

    def describe(self) -> str:
        """Return the standard description of the card."""
        return f"{self.name} is a {self.type} type Creature"
