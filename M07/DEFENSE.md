# M07 — DataDeck: defense notes

What the module is really about: **three patterns**, in order of difficulty.

| Exercise | Pattern | One-line idea |
|---|---|---|
| ex0 | Abstract Factory | one object that creates a whole *family* of related objects |
| ex1 | Capabilities (mixins) | behaviour added to a class by a second parent, not by inheritance from Creature |
| ex2 | Strategy | the *algorithm* is an object, passed in from outside, so the caller stops using `if`s |

Files at the repo root: `battle.py` (ex0), `capacitor.py` (ex1), `tournament.py` (ex2).
Each exercise lives in its own package: `ex0/`, `ex1/`, `ex2/` with `__init__.py`.

---

## ex0 — Abstract Factory

### Classes

```
Creature (ABC)                         CreatureFactory (ABC)
├── Flameling   Fire        Ember       ├── FlameFactory  → Flameling / Pyrodon
├── Pyrodon     Fire/Flying Flamethrower├── AquaFactory   → Aquabub   / Torragon
├── Aquabub     Water       Water Gun
└── Torragon    Water       Hydro Pump
```

Two **separate** trees. The only link is the return type: `create_base() -> Creature`.

### Signatures

```python
class Creature(ABC):
    def __init__(self, name: str, creature_type: str) -> None: ...
    @abstractmethod
    def attack(self) -> str: ...
    def describe(self) -> str: ...        # concrete, inherited by all

class CreatureFactory(ABC):
    @abstractmethod
    def create_base(self) -> Creature: ...
    @abstractmethod
    def create_evolved(self) -> Creature: ...
```

### Expected output (`python3 battle.py`)

```
Testing factory
Flameling is a Fire type Creature
Flameling uses Ember!
Pyrodon is a Fire/Flying type Creature
Pyrodon uses Flamethrower!

Testing factory
Aquabub is a Water type Creature
Aquabub uses Water Gun!
Torragon is a Water type Creature
Torragon uses Hydro Pump!

Testing battle
Flameling is a Fire type Creature
vs.
Aquabub is a Water type Creature
fight!
Flameling uses Ember!
Aquabub uses Water Gun!
```

### Build order

1. `creature.py`: `Creature(ABC)`, `__init__` storing `self.name`/`self.type`,
   abstract `attack`, concrete `describe` → `f"{self.name} is a {self.type} type Creature"`.
2. `creatures.py`: four subclasses. Each `__init__(self)` is **empty of parameters** and calls
   `super().__init__("<Name>", "<Type>")`. Each `attack` returns one f-string.
3. `factory.py`: `CreatureFactory(ABC)` with two abstract methods; then two factories
   returning instances. Import the concrete classes **here only**.
4. `ex0/__init__.py`: import and `__all__` **only** the three factories.
5. `battle.py`: `test_factory(factory)` and `test_battle(first, second)`.

### Pitfalls that actually happen

- `create_eloved` instead of `create_evolved` — the evaluator calls the subject's name; `AttributeError`.
- Using `name`/`creature_type` inside `describe` — they are `__init__` locals, they don't exist there. Use `self.name`, `self.type`.
- Forgetting `self.` in the child's `super().__init__` call — `TypeError: missing 2 required positional arguments`.
- Exporting `Flameling` from `__init__.py` — hard requirement broken.
- `describe` overridden in a child — duplicated logic, and the "concrete generic method" requirement is gone.
- `Creature` without `@abstractmethod` — `Creature("X", "Y")` then works, which is wrong.

### Self-check

```bash
python3 battle.py                 # output == subject
python3 -c "import ex0; print(hasattr(ex0, 'Flameling'))"   # False
python3 -c "from ex0.creature import Creature; Creature('a','b')"  # TypeError
flake8 . && mypy .                # clean
```

---

## ex1 — Capabilities (mixins)

### Idea

`HealCapability` and `TransformCapability` are **interfaces + state**, and they
**do not inherit from `Creature`**. A concrete creature inherits from both:

```python
class Sproutling(Creature, HealCapability): ...
class Shiftling(Creature, TransformCapability): ...
```

### Classes

```
Creature + HealCapability       Creature + TransformCapability
├── Sproutling  Grass           ├── Shiftling  Normal
└── Bloomelle   Grass/Fairy     └── Morphagon  Normal/Dragon
   HealingCreatureFactory          TransformCreatureFactory
```

### Strings (exact)

| Creature | describe type | attack | capability action |
|---|---|---|---|
| Sproutling | Grass | `uses Vine Whip!` | `heals itself for a small amount` |
| Bloomelle | Grass/Fairy | `uses Petal Dance!` | `heals itself and others for a large amount` |
| Shiftling | Normal | `attacks normally.` / `performs a boosted strike!` | `shifts into a sharper form!` / `returns to normal.` |
| Morphagon | Normal/Dragon | `attacks normally.` / `unleashes a devastating morph strike!` | `morphs into a dragonic battle form!` / `stabilizes its form.` |

### Transform state

`TransformCapability` owns the flag, e.g. `_transformed: bool = False`.
`transform()` sets it `True` and returns a string; `revert()` sets it `False`.
`attack()` in Shiftling/Morphagon checks `self._transformed`:

```python
def attack(self) -> str:
    if self._transformed:
        return f"{self.name} performs a boosted strike!"
    return f"{self.name} attacks normally."
```

### `capacitor.py` output

```
Testing Creature with healing capability
base:
Sproutling is a Grass type Creature
Sproutling uses Vine Whip!
Sproutling heals itself for a small amount
evolved:
Bloomelle is a Grass/Fairy type Creature
Bloomelle uses Petal Dance!
Bloomelle heals itself and others for a large amount

Testing Creature with transform capability
base:
Shiftling is a Normal type Creature
Shiftling attacks normally.
Shiftling shifts into a sharper form!
Shiftling performs a boosted strike!
Shiftling returns to normal.
evolved:
Morphagon is a Normal/Dragon type Creature
Morphagon attacks normally.
Morphagon morphs into a dragonic battle form!
Morphagon unleashes a devastating morph strike!
Morphagon stabilizes its form.
```

### Build order

1. `capabilities.py`: two ABCs, abstract methods only; `TransformCapability` keeps the flag.
2. `healing.py` / `transforming.py`: the four classes, two parents each.
3. `factories.py`: two factories. Returning the concrete type
   (`def create_base(self) -> Sproutling`) is legal (covariant) and removes casts in `capacitor.py`.
4. `ex1/__init__.py`: factories only.
5. `capacitor.py`: healing block, blank line, transform block.

### Pitfalls

- `class HealCapability(Creature)` — explicitly forbidden; capabilities must be usable by non-Creatures.
- Forgetting that `attack` must be implemented — `TypeError` on instantiation (the ABC reminds you).
- Putting the transform flag in `Creature` — it belongs to the capability.
- Reusing one object for both scenarios — state persists; create fresh instances.
- `super().__init__("Shiftling", "Normal")` must still be called in the child.

### Self-check

```bash
python3 capacitor.py      # output == subject
python3 -c "from ex1 import HealingCreatureFactory as F; print(type(F().create_base()).__name__)"
```

---

## ex2 — Strategy

### Idea

The tournament must not know *how* a creature fights. It receives
`(factory, strategy)` pairs and calls `strategy.act(creature)`.

```python
class BattleStrategy(ABC):
    @abstractmethod
    def is_valid(self, creature: Creature) -> bool: ...
    @abstractmethod
    def act(self, creature: Creature) -> list[str]: ...

class NormalStrategy(BattleStrategy):      # any creature: attack
class AggressiveStrategy(BattleStrategy):  # TransformCapability: transform, attack, revert
class DefensiveStrategy(BattleStrategy):   # HealCapability: attack, heal
```

`is_valid` uses `isinstance(creature, TransformCapability)` / `HealCapability` — **not names**.
`act` calls `is_valid` itself and raises on mismatch:

```python
raise InvalidStrategyError(
    f"Invalid Creature '{creature.name}' for this aggressive strategy"
)
```

### `tournament.py` output (structure)

```
Tournament 0 (basic)
 [ (Flameling+Normal), (Sproutling+Defensive) ]
*** Tournament ***
2 opponents involved

* Battle *
Flameling is a Fire type Creature
vs.
Sproutling is a Grass type Creature
now fight!
Flameling uses Ember!
Sproutling uses Vine Whip!
Sproutling heals itself for a small amount
```

Every pair fights once (`i < j`). On `InvalidStrategyError` the tournament prints
`Battle error, aborting tournament: <message>` and **stops** (no further battles).

### Build order

1. `strategy.py`: `InvalidStrategyError`, `BattleStrategy`, three strategies.
2. `tournament.py`: `fight(first, second) -> bool`, `run(title, opponents)`, `main()`.
3. Create opponents from ex0/ex1 factories — no concrete Creature imported in the script.

### Pitfalls

- Deciding validity by `creature.name` instead of `isinstance` — breaks the moment a new family appears.
- `act` printing instead of returning — then the tournament can't control ordering; either is acceptable,
  but be consistent and explain the choice.
- Catching the exception too late (after printing the second action) — the subject aborts at the error.
- Calling `factory.create_evolved()` — the scenario uses **base** creatures.
- Iterating `for a in opponents: for b in opponents:` — each pair would fight twice.

---

## Defense Q&A

**Q: Why an abstract factory instead of `create(kind: str)`?**
A string switch has no type contract, mypy can't check typos, and every new family edits the
switch. Two methods force each family to provide both stages; adding a family touches one file.

**Q: Why is `attack` abstract but `describe` concrete?**
Behaviour differs per creature (different text, and in ex1 different logic depending on state),
so each class supplies it. `describe` is the same logic for all — different only by data (`self.name`),
so it lives once in the base.

**Q: What does `super().__init__(...)` do here?**
Runs `Creature.__init__` for the instance, so `name`/`type` are stored once, in the base,
instead of being duplicated in every child.

**Q: What is the MRO of `Shiftling`?**
`Shiftling → Creature → TransformCapability → ABC → object`. Python looks for an attribute
in that order; `attack` is found in `Shiftling`, `describe` in `Creature`.

**Q: Why don't capabilities inherit from `Creature`?**
They must be reusable by anything (the subject says "these capabilities will not only apply to
Creature"). Inheriting would drag in `name`, `type`, `describe` and force an `attack` implementation
on a capability.

**Q: How does transform state persist?**
It's an instance attribute (`self._transformed`) set in `transform()` and cleared in `revert()`;
`attack()` reads it. Class-level default `False` gives every instance its own initial value.

**Q: Why `is_valid` and `act` separately?**
`is_valid` is a cheap question the caller can ask before acting (and it powers the tournament's
filtering); `act` is the action and must refuse illegal combinations with an exception.

**Q: Why an exception instead of returning `None`?**
A wrong strategy/creature pair is a programming error, not a normal outcome; failing loudly with a
clear message is better than silently doing nothing. `InvalidStrategyError` is dedicated so the
caller can catch exactly it.

**Q: How do you add a new family without touching `tournament.py`?**
New creatures + new factory, import the factory in `main()`. The tournament only knows
`CreatureFactory` and `BattleStrategy`.

**Q: Why must `__init__.py` not export concrete Creature?**
The package must expose *factories only*, so client code depends on the abstraction, not on
implementations. It's the whole point of the pattern — and it's an explicit requirement.

**Q: mypy/flake8 — what do they actually catch?**
mypy: wrong signatures, missing overrides, `NameError`-class bugs, incompatible returns.
flake8: style (line length, spacing, unused imports). Neither catches a wrong *name* like
`create_eloved` — that's why you compare against the subject.

---

## Resources

- ABC: <https://docs.python.org/3/library/abc.html>
- `super()` and MRO: <https://docs.python.org/3/library/functions.html#super>
- Abstract factory (concept): <https://refactoring.guru/design-patterns/abstract-factory>
- Strategy (concept): <https://refactoring.guru/design-patterns/strategy>
- Mixins in Python: <https://realpython.com/python-mixins/>
- `isinstance` and ABCs: <https://docs.python.org/3/library/functions.html#isinstance>
- Exceptions: <https://docs.python.org/3/tutorial/errors.html>
- flake8: <https://flake8.pycqa.org/> · mypy: <https://mypy.readthedocs.io/>
