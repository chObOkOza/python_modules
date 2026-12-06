# M01–M06 — refresher

For recall before an evaluation: the concept, the smallest code that shows it, the traps,
and the questions. Skim the traps last — that's what they ask.

---

## M01 — CodeCultivation: OOP basics

Exercises: Planting Your First Seed · Garden Data Organizer · Plant Growth Simulator ·
Plant Factory · Garden Security System · Specialized Plant Types · Garden Analytics.

### Concepts

```python
class Plant:
    kind = "plant"                    # class attribute: shared by all instances

    def __init__(self, name: str, height: int) -> None:
        self.name = name              # instance attribute: per object
        self.__height = height        # "private" by convention (name-mangled to _Plant__height)

    def grow(self, amount: int) -> None:
        self.__height += amount

    def get_height(self) -> int:      # getter, because __height is hidden
        return self.__height

    def describe(self) -> str:
        return f"{self.name}: {self.__height}cm"


class Flower(Plant):                  # inheritance
    def __init__(self, name: str, height: int, color: str) -> None:
        super().__init__(name, height)  # run the parent's __init__ first
        self.color = color

    def describe(self) -> str:         # overriding
        return f"{super().describe()}, {self.color}"
```

- `self` is the instance; Python passes it automatically.
- `__init__` initialises, it is not a constructor (`__new__` is); it must return `None`.
- Polymorphism: `for p in plants: print(p.describe())` calls the right version per object.
- Encapsulation in Python is **convention**, not enforcement: `_x` = internal, `__x` = mangled.

### Traps

- Mutable class attribute (`items = []`) shared by every instance — put it in `__init__`.
- Forgetting `super().__init__(...)` in the child → missing parent attributes, `AttributeError` later.
- `__height` is not truly private: it's `_Plant__height`, still reachable.
- Overriding `__init__` with a different signature breaks callers; keep it compatible.

### Q&A

**`self`?** The instance the method was called on. **`__init__` vs `__new__`?** `__new__` creates,
`__init__` initialises. **Inheritance vs composition?** "is-a" vs "has-a"; prefer composition when unsure.
**Is `__x` private?** No — name mangling only. **Class vs instance attribute?** One per class vs one per object.

---

## M02 — Garden Guardian: exceptions

Exercises: Agricultural Data Validation · Validation Pipeline · Different Types of Problems ·
Making Your Own Error Types · Finally Block.

### Concepts

```python
class ValidationError(Exception):
    """Raised when garden data is invalid."""


def parse_age(raw: str) -> int:
    try:
        age = int(raw)
    except ValueError as error:            # catch the specific type
        raise ValidationError(f"bad age: {raw!r}") from error
    else:                                  # runs only if no exception
        return age
    finally:                               # always runs
        print("done")
```

- Hierarchy: `BaseException` → `Exception` → `ValueError`, `TypeError`, `KeyError`, `IndexError`…
- `raise` re-raises; `raise X from e` keeps the chain (`__cause__`).
- `else` runs when `try` succeeded; `finally` runs in every case (including `return`).
- EAFP ("easier to ask forgiveness"): try it, catch the error — Pythonic.

### Traps

- Bare `except:` catches `KeyboardInterrupt`/`SystemExit` too — use `except Exception:`.
- Swallowing errors (`except: pass`) hides bugs; at minimum log/re-raise.
- Order matters: `except ValueError` before `except Exception`.
- `finally` with `return` overrides an earlier `return`/exception — avoid returns in `finally`.
- Custom exception with `pass` is fine, but give it a message and a docstring.

### Q&A

**Does `finally` always run?** Yes, even on `return`/exception (not on `os._exit`). **Why custom exceptions?**
Callers can catch exactly your error, and the name documents the failure. **`else`?** Code that should run
only when no exception occurred. **Re-raise?** `raise` alone inside `except`.

---

## M03 — Data Quest: collections

Exercises: Command Quest · Score Cruncher · Position Tracker · Achievement Hunter ·
Inventory Master · Stream Wizard · Data Alchemist.

### Concepts

```python
numbers = [3, 1, 2]
scores = {"ana": 10, "bob": 7}          # dict: insertion-ordered
tags = {"fire", "water"}                # set: unique, unordered, O(1) membership
point = (3, 4)                          # tuple: immutable

squares = [n * n for n in numbers if n % 2]      # list comprehension
by_score = sorted(scores.items(), key=lambda kv: kv[1], reverse=True)
for i, value in enumerate(numbers, start=1): ...
for name, score in zip(scores, scores.values()): ...
```

Generators (Stream Wizard):

```python
def read_lines(text: str):
    for line in text.splitlines():
        yield line.strip()
```

- `list` O(n) membership; `set`/`dict` O(1).
- `dict.get(key, default)` avoids `KeyError`; `setdefault` inserts if missing.
- Copies: `list(a)` is shallow; nested lists are still shared.

### Traps

- Mutating a list while iterating over it — iterate over a copy (`for x in list(items)`).
- Mutable default argument (`def f(items=[])`) — shared across calls; use `None` + create inside.
- `[[0] * 3] * 3` — three references to the **same** inner list.
- Sets are unordered: never rely on their iteration order for output.
- `sorted` returns a new list; `list.sort` mutates and returns `None`.

### Q&A

**List vs tuple?** Mutable vs immutable (and hashable → usable as dict key). **Set vs list?** Membership
speed and uniqueness. **Shallow vs deep copy?** `copy.deepcopy` for nested structures. **Generator vs list?**
Lazy, one pass, constant memory. **Why `key=`?** Sort by a computed value, not the element itself.

---

## M04 — Data Archivist: files

Exercises: Ancient Text Recovery · Archive Creation · Stream Management · Vault Security.

### Concepts

```python
with open("data.txt", "r", encoding="utf-8") as handle:   # closes even on error
    text = handle.read()

with open("out.txt", "w", encoding="utf-8") as handle:    # "w" truncates, "a" appends
    handle.write(text)

for line in handle:                # streams line by line, constant memory
    process(line.rstrip("\n"))

handle.seek(0)                     # rewind
position = handle.tell()
```

Modes: `r` read, `w` write (truncate), `a` append, `x` create-only, `+` read/write, `b` binary.
`sys.stdin` / `sys.stdout` / `sys.stderr` for streams. `with` is a context manager — `__enter__`/`__exit__`.

### Traps

- No `encoding="utf-8"` → platform-dependent decoding, `UnicodeDecodeError` on some files.
- Opening `w` "just to check" — it erases the file immediately.
- Reading a huge file with `.read()` — memory; iterate instead.
- `line` includes `\n`; `.rstrip("\n")` when comparing.
- Writing a list directly — `write()` needs a string; use `write("\n".join(lines))`.
- Forgetting `with` → file stays open; in a loop you run out of descriptors.

### Q&A

**Why `with`?** Guaranteed close (and cleanup) via context manager, even on exception. **Text vs binary?**
Text decodes/encodes with an encoding; binary (`rb`) gives `bytes`. **`read()` vs iteration?** Whole file vs
streaming. **`seek`/`tell`?** Move/read the position (text mode has restrictions). **Why UTF-8?** One encoding
for all platforms and most of the world's text.

---

## M05 — Code Nexus: ABC and polymorphism

Exercises: Data Processor · Polymorphic Processing of a Data Stream · Data Pipeline.

### Concepts

```python
from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    @abstractmethod
    def validate(self, data: Any) -> bool: ...

    @abstractmethod
    def ingest(self, data: Any) -> None: ...

    def output(self) -> tuple[int, str]:      # concrete: shared implementation
        ...


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        return isinstance(data, (int, float)) and not isinstance(data, bool)

    def ingest(self, data: Any) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        ...
```

- `ABC` + `@abstractmethod` → cannot instantiate; subclasses must override.
- Polymorphism: a function typed `DataProcessor` calls `validate`/`ingest` without knowing the concrete class.
- Duck typing: Python doesn't need the base class, only the methods — but ABCs make the contract explicit and
  mypy-checkable.
- `isinstance(x, DataProcessor)` works with ABCs (including virtual subclasses).

### Traps

- `class X(ABC)` with **no** `@abstractmethod` → instantiable; ABC alone does nothing.
- Forgetting to implement one abstract method → `TypeError: Can't instantiate abstract class`.
- Abstract method with a body still must be overridden (the body is only reachable via `super()`).
- Mixing `bool` and `int` in numeric validation — `isinstance(True, int)` is `True`.

### Q&A

**Abstract class vs interface?** Python has no separate interface; an ABC with only abstract methods plays that role.
**Why ABC at all?** Explicit contract, early error, mypy support. **MRO?** The order Python searches for methods;
`Child → Parent → … → object`. **Can you instantiate with all methods implemented?** Yes — then it's concrete.

---

## M06 — The Codex: imports

Parts: The Sacred Scroll (`__init__.py`) · Import Transmutation · The Great Pathway Debate ·
Breaking the Circular Curse.

### Concepts

```
project/
├── main.py
└── alchemy/
    ├── __init__.py        # runs when the package is imported
    ├── elements.py
    └── potions.py
```

```python
# absolute — recommended
from alchemy.elements import fire

# relative — only makes sense inside a package, never in a script run directly
from .elements import fire
from ..core import base
```

- A **module** is a `.py` file; a **package** is a directory with `__init__.py`.
- `__init__.py` decides the package's public API: import + `__all__`.
- Python finds modules via `sys.path` (script directory, `PYTHONPATH`, site-packages).
- `python3 script.py` sets `sys.path[0]` to the script's folder — that's why relative imports fail there.
  Use `python3 -m package.module` to run inside the package.

Circular imports:

```python
# a.py imports b.py; b.py imports a.py
# fix 1: move the shared thing to a third module
# fix 2: import inside the function (lazy)
# fix 3: import the module, not the name:  from . import b   (then b.thing)
```

### Traps

- `from .elements import fire` in a file executed as a script → `ImportError: attempted relative import with no known parent package`.
- Circular import at module top level → `ImportError` / partially initialised module (`None` attributes).
- Name shadowing: a local `random.py` breaks `import random`.
- Heavy work in `__init__.py` → every import pays for it, and cycles get worse.
- `from x import *` without `__all__` → leaks internals; the P07 rule ("expose factories only") depends on this.

### Q&A

**Why `__init__.py`?** Marks a package, runs initialisation, defines the public interface. **Absolute vs relative?**
Absolute is unambiguous and survives refactors; relative is shorter inside a package. **How does Python find a module?**
`sys.path` search, in order. **How to break a cycle?** Restructure, lazy import, or import the module rather than the name.
**What does `__all__` do?** Controls `from pkg import *` and documents the public API.

---

## One-line recall sheet

| Module | One sentence |
|---|---|
| M01 | A class is a blueprint; `self` is the object; inheritance shares, composition delegates |
| M02 | Catch specific exceptions, `finally` cleans up, custom exceptions name your failures |
| M03 | list/dict/set/tuple + comprehensions; choose by lookup cost and mutability |
| M04 | `with open(path, mode, encoding=...)`; stream instead of reading everything |
| M05 | ABC + `@abstractmethod` = contract; callers depend on the interface, not the class |
| M06 | Package = folder + `__init__.py`; absolute imports; cycles broken by restructure or lazy import |
