"""Public interface of the ``ex0`` package: factories only.

Concrete Creature classes are deliberately NOT imported here, so neither
``from ex0 import *`` nor ``ex0.Flameling`` can reach them. Whoever wants a
Creature must go through a factory.
"""

from .factory import AquaFactory, CreatureFactory, FlameFactory

__all__ = ["CreatureFactory", "FlameFactory", "AquaFactory"]
