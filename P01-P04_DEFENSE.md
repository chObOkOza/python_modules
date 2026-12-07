# P01–P04 — defense notes (deep)

Four modules, four skills: **modelling with objects** (P01), **failing well** (P02),
**choosing the right container** (P03), **talking to the outside world** (P04).

These are the modules everything else stands on. P06bis is P01 + P05bis is P03/P06bis;
if you can explain P01–P04 properly, the rest is pattern names.

How to use this file: read a section, close it, then explain it out loud in your own words.
The **Q&A** at the end of each module is what the evaluator will actually ask.

---

# P01 — CodeCultivation: object-oriented basics

## What you build

| ex | file | what it does |
|---|---|---|
| 0 | `ft_garden_intro.py` | print a plant — variables and f-strings, no class yet |
| 1 | `ft_garden_data.py` | organise several plants (lists/dicts of data) |
| 2 | `ft_plant_growth.py` | a `Plant` that **changes state**: grow, age |
| 3 | `ft_plant_factory.py` | a **factory**: one function that returns a ready plant |
| 4 | `ft_garden_security.py` | hide attributes, validate in setters (`__height`, `get_*`/`set_*`) |
| 5 | `ft_plant_types.py` | inheritance: `Plant` → `Flower`, `Tree` |
| 6 | `ft_garden_analytics.py` | aggregate several plants: totals, averages, sorting |

The progression is the point: **data → object → object with state → object with rules →
family of objects**. Every OOP course does this; here it's a garden.

## The mental model

- **Class** = the recipe / the blueprint. It exists once, in memory, as an object itself.
- **Instance** = the cake. You can bake many from one recipe; each has its own ingredients.
- `self` = "this particular cake".

```python
class Plant:
    kind = "plant"                 # class attribute → lives on the class, shared

    def __init__(self, name: str) -> None:
        self.name = name           # instance attribute → lives on the instance

p = Plant("Rose")
print(p.name, Plant.kind, p.kind)  # Rose plant plant
```

## 1. What happens when you write `p = Plant("Rose")`

1. Python calls `Plant.__call__`, which does `__new__` (allocate the object) then `__init__`
   (initialise it).
2. `__new__` returns the instance; `__init__` receives it as `self` and **must return `None`**.
   Returning anything else is a `TypeError`.
3. `self.name = name` writes into the instance's `__dict__`.

You can see it:

```python
p = Plant("Rose")
print(p.__dict__)          # {'name': 'Rose'}
print(Plant.__dict__.keys())  # includes 'kind', '__init__', ...
```

Attribute lookup order: **instance `__dict__` → class `__dict__` → base classes → `__getattr__`**.
That's why `p.kind` finds the class attribute, and `p.name` finds the instance one.

## 2. Why `self` is explicit

A function defined in a class is a **descriptor**. `p.grow` doesn't return the plain function —
it returns a *bound method*, with `p` already inserted as the first argument:

```python
class Plant:
    def grow(self, cm: int) -> None:
        self.height += cm

p = Plant()
p.grow(5)          # Python runs Plant.grow(p, 5)
Plant.grow(p, 5)   # exactly the same thing
```

So `self` isn't magic and isn't a keyword — it's just the first parameter. You could name it
`this`, but every Python programmer would hate you.

## 3. Instance vs class attributes — and the mutable trap

```python
class Garden:
    plants = []            # ONE list, shared by every garden  ← bug

    def __init__(self) -> None:
        self.plants = []   # one list per garden  ← correct
```

```python
a, b = Garden(), Garden()
a.plants.append("rose")
print(b.plants)            # ['rose']  ← the class attribute was mutated
```

Rule: **mutable defaults go in `__init__`**, immutables (strings, numbers, tuples) are fine
as class attributes.

Same trap with function defaults:

```python
def add(item, bucket=[]):   # bucket is created ONCE, at def time
    bucket.append(item)
    return bucket
```

Use `bucket=None` and create the list inside.

## 4. Encapsulation: `_`, `__`, and properties

Python has **no real private**. It has conventions:

```python
class Plant:
    def __init__(self) -> None:
        self.name = "Rose"       # public
        self._height = 0         # "internal, please don't touch" (convention only)
        self.__age = 0           # name-mangled to _Plant__age

p = Plant()
print(p._height)          # 0 — works, just rude
print(p._Plant__age)      # 0 — mangling is not security
```

**Why mangling exists:** to avoid collisions in subclasses (`__age` in `Plant` and `__age` in
`Flower` become `_Plant__age` and `_Flower__age` — two different attributes).

**Getters/setters vs properties.** A Java-style pair is fine for the subject:

```python
def get_height(self) -> int:
    return self.__height

def set_height(self, cm: int) -> None:
    if cm < 0:
        raise ValueError("height must be >= 0")
    self.__height = cm
```

The Pythonic upgrade is a property — the caller writes `plant.height = 10`, the validation
still runs:

```python
@property
def height(self) -> int:
    return self.__height

@height.setter
def height(self, cm: int) -> None:
    if cm < 0:
        raise ValueError("height must be >= 0")
    self.__height = cm
```

**Why validate in the setter at all?** Because the object must never enter an invalid state.
`set_height(-5)` that silently accepts garbage means every later method has to re-check.

## 5. Inheritance, `super()`, and the MRO

```python
class Plant:
    def __init__(self, name: str, height: int) -> None:
        self.name = name
        self.height = height

class Flower(Plant):
    def __init__(self, name: str, height: int, color: str) -> None:
        super().__init__(name, height)   # run the parent's initialiser
        self.color = color
```

`super()` doesn't mean "the parent" literally — it means **"the next class in the MRO"**
(Method Resolution Order). For `Flower` the MRO is `Flower → Plant → object`, so `super()` in
`Flower.__init__` calls `Plant.__init__`.

With multiple inheritance the MRO is computed by **C3 linearisation**:

```python
class A: ...
class B(A): ...
class C(A): ...
class D(B, C): ...

print(D.__mro__)   # D, B, C, A, object
```

That's why cooperative `super().__init__(...)` chains work: each class calls the next one.
If a class in the chain forgets `super()`, the rest of the chain never runs — a classic bug.

`isinstance(x, Plant)` is `True` for `Flower` too. `type(x) is Plant` is not — use `isinstance`
unless you specifically need the exact class.

## 6. Polymorphism — one call, many behaviours

```python
for plant in garden:
    print(plant.get_info())   # Plant, Flower, Tree each answer differently
```

The caller doesn't branch on type; it calls the same method and the **object** decides.
In Python this also works without inheritance (duck typing): if it has `get_info()`, it's a plant
as far as the loop is concerned. Inheriting from a base class makes the contract explicit and
lets mypy check it.

**Overriding** = replacing a parent method in a child. **Overloading** (same name, different
parameters) doesn't exist in Python — the last definition wins; use default arguments or
`*args`.

## 7. Dunder methods worth knowing here

```python
class Plant:
    def __str__(self) -> str:        # print(p) / f"{p}"
        return f"{self.name} ({self.height}cm)"

    def __repr__(self) -> str:       # debugging, containers
        return f"Plant(name={self.name!r}, height={self.height!r})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Plant):
            return NotImplemented
        return self.name == other.name and self.height == other.height
```

- `__str__` → human-readable, used by `print` and f-strings.
- `__repr__` → unambiguous, used in the REPL and inside lists/dicts.
- `__eq__` without `__hash__` makes the object unhashable — relevant if you put plants in a set.

## 8. Composition — the alternative to inheritance

```python
class Flower:
    def __init__(self, name: str, color: str) -> None:
        self.plant = Plant(name)     # HAS-A
        self.color = color
```

Inheritance says **is-a** (`Flower` is a `Plant`). Composition says **has-a**
(a garden has plants). If you're unsure, composition is usually the safer choice — it doesn't
drag the parent's whole interface into the child.

## Traps

- `__init__` returning something → `TypeError: __init__() should return None`.
- Forgetting `super().__init__()` → the parent's attributes never exist; `AttributeError` later.
- `class Plant: plants = []` → shared list across instances.
- `def add(x, bag=[])` → shared list across calls.
- Shadowing: parameter `name` and `self.name` are two different things; inside a method use `self.name`.
- `p.height = -5` when validation lives only in `set_height` — the attribute is public, so the rule is bypassed. Either keep it private or use a property.
- `type(x) is Plant` instead of `isinstance(x, Plant)` — breaks with subclasses.

## Defense Q&A

**Q: Class vs instance?** A class is a blueprint object; an instance is a concrete object built from it. Class attributes are shared; instance attributes belong to one object.

**Q: What is `self`?** The instance the method was called on, passed automatically because `p.m()` is `Plant.m(p)`.

**Q: `__init__` vs `__new__`?** `__new__` allocates and returns the object; `__init__` initialises it and returns `None`. You almost never override `__new__`.

**Q: Is `__age` private?** No — it's name-mangled to `_Class__age`. Python privacy is convention, not enforcement.

**Q: Why use `super()`?** To run the next initialiser in the MRO instead of hardcoding the parent, so multiple inheritance and refactors keep working.

**Q: What is the MRO?** The linear order Python searches for an attribute/method: `Child → Parent → … → object`, computed by C3.

**Q: What's the difference between overriding and overloading?** Overriding = a child replaces a parent method (same signature). Overloading = same name, different parameters — not supported in Python.

**Q: When composition over inheritance?** When the relationship is "has-a", or when you'd inherit only to reuse two methods and would otherwise inherit a lot of irrelevant interface.

**Q: What does `__str__` change?** `print(obj)` and f-strings; `__repr__` is for debugging and containers.

**Q: Why is `plants = []` in the class body a bug?** It's created once at class creation and shared by every instance; mutating it through one instance affects all.

---

# P02 — Garden Guardian: exceptions

## What you build

| ex | file | what it does |
|---|---|---|
| 0 | `ft_first_exception.py` | first `try/except`: catch a bad conversion |
| 1 | `ft_raise_exception.py` | raise your own error when data is invalid |
| 2 | `ft_different_errors.py` | several handlers: `ValueError`, `TypeError`, `ZeroDivisionError` |
| 3 | `ft_custom_errors.py` | define your own exception class |
| 4 | `ft_finally_block.py` | cleanup that always runs |
| 5 | `ft_garden_management.py` | everything together: validate, raise, catch, report |

## 1. What an exception actually is

An exception is an **object** created at the `raise` point:

```python
raise ValueError("bad height: -5")
```

Python builds a `ValueError` instance, attaches a **traceback** (the stack of frames from the
`raise` up to the caller), and starts unwinding: each frame is exited until a matching
`except` is found. If none is found, the program stops and prints the traceback.

The hierarchy matters because `except` matches **subclasses**:

```
BaseException
├── SystemExit          ← sys.exit()
├── KeyboardInterrupt   ← Ctrl-C
└── Exception
    ├── ValueError          wrong value, right type
    ├── TypeError           wrong type
    ├── KeyError            missing dict key
    ├── IndexError          list index out of range
    ├── FileNotFoundError   (subclass of OSError)
    ├── ZeroDivisionError
    └── ... your own classes
```

`except Exception:` catches the normal errors and **not** `KeyboardInterrupt`/`SystemExit`.
`except:` catches everything, including Ctrl-C — almost always a bug.

## 2. The full statement

```python
try:
    value = int(raw)
except ValueError as error:        # only this type
    print(f"not a number: {raw!r} ({error})")
except (TypeError, KeyError) as error:   # several types, one handler
    print(f"bad input: {error}")
else:
    print("only runs when no exception happened")
finally:
    print("always runs — cleanup")
```

Execution order:

1. `try` body runs.
2. On exception → find the first matching `except` → run it → **skip `else`**.
3. No exception → run `else`.
4. `finally` runs in **every** case: no exception, handled exception, unhandled exception,
   `return`, `break`, `continue`.

**Return interaction** (a favorite question):

```python
def f() -> str:
    try:
        return "try"
    finally:
        return "finally"     # ← wins; "try" is discarded
```

A `return` inside `finally` silently swallows exceptions — avoid it.

## 3. Raising properly

```python
if height < 0:
    raise ValueError("height must be >= 0")
```

- `raise` inside `except` (bare) re-raises the current exception.
- `raise NewError("...") from error` sets `__cause__` — the traceback shows
  "The above exception was the direct cause of the following exception".
- Without `from`, Python still chains via `__context__` ("During handling of the above
  exception, another exception occurred"), which is noisier and less intentional.

```python
try:
    height = int(raw)
except ValueError as error:
    raise ValueError(f"height must be an integer, got {raw!r}") from error
```

## 4. Custom exceptions

```python
class GardenError(Exception):
    """Base class for every error in the garden."""


class InvalidHeightError(GardenError):
    def __init__(self, value: int) -> None:
        super().__init__(f"invalid height: {value}")
        self.value = value
```

Why a class and not just `ValueError`?

- the caller can catch **exactly** your failure: `except InvalidHeightError:`
- a base class (`GardenError`) lets callers catch the whole family
- extra fields (`value`, `field`, `line`) carry context the message can't
- the name documents the failure

Catch order: **most specific first**. `except GardenError` before `except InvalidHeightError`
makes the second unreachable.

## 5. EAFP vs LBYL

- **LBYL** — look before you leap: `if key in d: x = d[key]`.
- **EAFP** — easier to ask forgiveness: `try: x = d[key] except KeyError:`.

Python style leans EAFP, because between the check and the use something can change (in
threads, or in a different process touching the same file). But for cheap, obvious checks
(`if raw.isdigit()`) LBYL is fine and clearer.

## 6. What "handle gracefully" means in this module

Not "never crash". It means:

1. catch the **expected** failures (bad input, missing file, division by zero),
2. print a message a human can act on,
3. keep the program in a valid state, or exit with a clear error,
4. never show a raw traceback for user input.

Anti-patterns:

```python
except:                 # catches Ctrl-C, hides bugs
    pass                # silently ignores the failure

except Exception:       # too broad if you only expect ValueError
    print("error")
```

## 7. Debugging exceptions

- Read the **last line** first: the exception type and message.
- Then the **first frame in your code** (the traceback lists frames bottom-up).
- `error.args` — the arguments the exception was created with.
- `traceback.format_exc()` — the full text, if you need to log it.
- `raise ... from error` — keeps the original cause visible.

## Traps

- `except:` or `except BaseException:` — swallows Ctrl-C and `sys.exit`.
- `except Exception: pass` — the bug disappears, and appears later somewhere else.
- Catching too late: by the time you catch, the invalid state was already stored.
- `finally` with `return` — swallows the exception.
- `assert` as validation — stripped under `python -O`, and it's for programmer assumptions.
- Building the message with `+` and non-strings — use f-strings.
- Raising `Exception("...")` instead of a specific type — the caller can't catch selectively.

## Defense Q&A

**Q: Does `finally` always run?** Yes — after `try`/`except`/`else`, on `return`, `break`,
`continue`, and on an unhandled exception (then the exception continues). Only a hard process
kill skips it.

**Q: `else` vs code after the `try`?** `else` runs only if `try` finished without an exception;
code after the block runs in both cases and can't distinguish them.

**Q: Why custom exceptions?** Selective catching, a family base class, extra context fields,
self-documenting names.

**Q: `raise` vs `raise X from e`?** Bare `raise` re-raises the current exception; `from` sets an
explicit cause chain, which makes the traceback readable.

**Q: What's the difference between `ValueError` and `TypeError`?** Right type, wrong value
(`int("abc")` → `ValueError`) vs wrong type entirely (`"a" + 1` → `TypeError`).

**Q: Is `except Exception` bad?** Not inherently — at a top-level boundary it's correct. It's bad
when you use it to avoid thinking about which errors you expect.

**Q: What does the traceback show?** The call stack from the outermost frame to the `raise`
point, the exception type, and the message — plus chained causes.

**Q: EAFP vs LBYL?** Try-it-and-catch vs check-first. Python favors EAFP where a check could
race or duplicate work.

**Q: What happens to the exception object after `except`?** It's deleted at the end of the block
(the name is unbound) to break reference cycles.

**Q: How do you test that a function raises?** `with pytest.raises(ValueError):` or a manual
`try/except` with a flag — the subject's tests call the function and check output.

---

# P03 — Data Quest: collections

## What you build

| ex | file | what it does |
|---|---|---|
| 0 | `ft_command_quest.py` | read `sys.argv`, report program name / args / count |
| 1 | `ft_score_analytics.py` | sums, max/min, average, rounding |
| 2 | `ft_coordinate_system.py` | positions as tuples/dicts, distances (`math.sqrt`) |
| 3 | `ft_achievement_hunter.py` | unique achievements → **sets**, union/intersection |
| 4 | `ft_inventory_master.py` | inventory → **dict**, counts, updates |
| 5 | `ft_stream_wizard.py` | **generators**: process data lazily |
| 6 | `ft_data_alchemist.py` | comprehensions, aggregation, sorting |

## 1. The four containers — what they really are

| type | literal | mutable | ordered | lookup | actually |
|---|---|---|---|---|---|
| `list` | `[1, 2]` | yes | yes | O(n) `in` | dynamic array of pointers |
| `tuple` | `(1, 2)` | no | yes | O(n) `in` | fixed array of pointers |
| `dict` | `{"a": 1}` | yes | insertion order (3.7+) | O(1) | hash table |
| `set` | `{1, 2}` | yes | no | O(1) | hash table, keys only |

Why this matters at the defense: choosing a list for "is this name already seen?" is O(n²) over
the whole run; a `set` makes it O(n). That's the difference between "works" and "works at scale".

**`list` under the hood:** contiguous array of pointers plus a length. `append` is amortised
O(1) — when full, Python allocates a bigger block (over-allocation ~1.125×) and copies.
`insert(0, x)` is O(n) because everything shifts. That's why `deque` exists for queues
(not needed here, but a good answer).

**`tuple`:** immutable, so it can be **hashed** (if its elements are hashable) and used as a dict
key. Also cheaper and signals "this is a record, not a collection".

**`dict`:** open-addressing hash table; insertion order is a language guarantee since 3.7.
Keys must be hashable; values can be anything.

**`set`:** same table, keys only. Iteration order is unspecified — never print a set and expect
a stable order in an exercise.

## 2. Hashability — the question behind `KeyError`

An object is hashable if it has a stable `__hash__` and `__eq__` consistent with it.

```python
{(1, 2): "point"}          # OK: tuple of ints
{[1, 2]: "point"}          # TypeError: unhashable type: 'list'
{"a": 1}.get("b", 0)       # 0 — no exception
```

Lists/dicts/sets are unhashable because they're mutable: their hash could change while they
sit in a table. Tuples are hashable only if all elements are.

## 3. Copy semantics — the bug you'll hit

```python
a = [1, 2, 3]
b = a              # same object, two names
b.append(4)
print(a)           # [1, 2, 3, 4]  ← "a changed"

c = a[:]           # shallow copy
d = list(a)        # shallow copy
e = a.copy()       # shallow copy
```

**Shallow** means the outer container is new, but nested objects are still shared:

```python
grid = [[0, 0], [0, 0]]
copy = grid[:]
copy[0][0] = 9
print(grid)        # [[9, 0], [0, 0]]  ← inner list shared
```

For nested data: `import copy; copy.deepcopy(grid)`.

The classic constructor bug:

```python
row = [0] * 3
grid = [row] * 3        # three references to ONE list
grid[0][0] = 1
# [[1,0,0],[1,0,0],[1,0,0]]
```

## 4. Comprehensions

```python
squares = [n * n for n in range(5) if n % 2 == 0]
by_len = {word: len(word) for word in words}
unique = {c.lower() for c in text if c.isalpha()}
pairs = [(i, v) for i, v in enumerate(values)]
```

- The expression is evaluated per item; the `if` filters.
- A comprehension has its own scope (the loop variable doesn't leak).
- Nested comprehensions exist, but if you need three levels, write a loop — readability wins.
- Generator expression: `(n * n for n in data)` — lazy, one pass, constant memory.

## 5. Iteration protocol and generators

Anything with `__iter__` returning an iterator (`__next__`) can be looped:

```python
it = iter([1, 2, 3])
next(it)      # 1
next(it)      # 2
next(it)      # 3
next(it)      # StopIteration
```

A generator is a function with `yield`; calling it returns a generator object, and the function's
frame is **suspended** at each `yield`:

```python
def even_numbers(values: list[int]):
    for v in values:
        if v % 2 == 0:
            yield v

for n in even_numbers([1, 2, 3, 4]):
    print(n)          # 2, 4
```

Properties that matter at the defense:

- lazy — nothing runs until you iterate;
- one pass — after exhaustion it's empty (`list(gen)` twice → second is `[]`);
- constant memory — it doesn't build the whole result;
- `yield from` delegates to another iterable.

## 6. The functions that do the work

```python
sorted(plants, key=lambda p: p.height, reverse=True)   # new list, stable
list.sort(...)                                          # in place, returns None
sum(values), max(values), min(values)
max(plants, key=lambda p: p.height)                     # the object, not the number
enumerate(values, start=1)                              # (index, value)
zip(names, heights)                                     # pairs, stops at the shortest
any(...), all(...)
```

`sorted` is **stable**: equal keys keep their original order — that's why you can sort by one
key, then by another, and get a multi-key sort.

## 7. Dict patterns you'll use

```python
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1

counts.setdefault("new", []).append(item)   # insert-if-missing

for key, value in counts.items(): ...
for key in counts: ...                      # keys
for value in counts.values(): ...
```

`d[key]` raises `KeyError`; `d.get(key)` returns `None`; `d.get(key, default)` returns the
default. `pop(key, default)` removes and returns.

## Traps

- Mutating a list while iterating it — items get skipped; iterate over a copy (`for x in list(items)`).
- Mutating a dict while iterating — `RuntimeError: dictionary changed size during iteration`.
- `list.remove(x)` removes the **first** match and is O(n); removing inside a loop is O(n²).
- `sorted(...)` result ignored (it returns a new list), or `list.sort()` result used (it's `None`).
- Relying on set order for output.
- `[[]] * 3` or `[row] * 3` — aliasing.
- `sum` over strings → `TypeError`; use `"".join(...)`.
- Comparing floats for equality after division — use `round` or a tolerance.

## Defense Q&A

**Q: list vs tuple?** Mutable vs immutable; tuple is hashable (usable as a key), cheaper, and
communicates a fixed record.

**Q: Why is `x in list` slow?** Linear scan O(n). `set`/`dict` hash the value and jump — O(1)
average.

**Q: What makes something hashable?** A stable `__hash__` consistent with `__eq__`; mutables
are excluded because their hash could change.

**Q: Shallow vs deep copy?** Shallow copies the outer container only (nested objects shared);
`copy.deepcopy` recursively copies.

**Q: What does a generator give you?** Laziness and constant memory; the cost is one pass and
no indexing.

**Q: Why is `sorted` stable?** Equal elements keep their relative order, which enables
multi-key sorting and predictable output.

**Q: `dict` ordering?** Insertion order, guaranteed since Python 3.7.

**Q: `enumerate` vs `range(len(x))`?** `enumerate` gives index and value without indexing;
cleaner and works on any iterable.

**Q: `zip` with different lengths?** Stops at the shortest (unless `strict=True` in 3.10+).

**Q: How do you remove duplicates and keep order?** `list(dict.fromkeys(items))`.

---

# P04 — Data Archivist: files

## What you build

| ex | file | what it does |
|---|---|---|
| 0 | `ft_ancient_text.py` | open and read a text file, report its content |
| 1 | `ft_archive_creation.py` | create a file and write data into it |
| 2 | `ft_stream_management.py` | read from `sys.stdin`, write to `sys.stdout`/`stderr` |
| 3 | `ft_vault_security.py` | robustness: missing file, permissions, bad content |

## 1. What `open()` actually does

```python
handle = open("data.txt", "r", encoding="utf-8")
```

1. Asks the OS for a **file descriptor** (a small integer; the process has a limited number of them).
2. Wraps it in a `TextIOWrapper` (text mode) around a `BufferedReader`.
3. Decodes bytes → `str` using the encoding (on read), encodes `str` → bytes (on write).

`open` is lazy: the read happens when you call `read()`/iterate, not at `open()`.

Text mode vs binary: `"rb"` gives `bytes`, no decoding, no newline translation. For text
exercises always pass `encoding="utf-8"` — otherwise you get the platform default and
`UnicodeDecodeError` on another machine.

## 2. Modes

| mode | meaning | if the file exists | if it doesn't |
|---|---|---|---|
| `r` | read | opens | `FileNotFoundError` |
| `w` | write | **truncates to zero** | creates |
| `a` | append | writes at the end | creates |
| `x` | exclusive create | `FileExistsError` | creates |
| `+` | read and write | — | — |
| `b` | binary | — | — |

`"w"` truncating at **open time** (not at write time) is the classic data-loss bug:

```python
open("log.txt", "w").close()   # file is now empty, before you wrote anything
```

## 3. `with` — why it's not optional

```python
with open("data.txt", "r", encoding="utf-8") as handle:
    text = handle.read()
# handle is closed here, even if read() raised
```

`with` uses the **context manager protocol**:

```python
class Resource:
    def __enter__(self):  return self
    def __exit__(self, exc_type, exc, tb):
        self.close()
        return False       # False → the exception propagates
```

For a file, `__exit__` flushes the buffer and closes the descriptor. Without `with` (or a manual
`try/finally`), you leak descriptors, and unflushed data can be lost if the process dies.

## 4. Reading strategies

```python
text = f.read()              # whole file → str (memory!)
line = f.readline()          # one line, includes "\n"
lines = f.readlines()        # list of lines (memory)
for line in f:               # streaming, constant memory — preferred
    process(line.rstrip("\n"))
chunk = f.read(1024)         # n characters (text) / bytes (binary)
```

For a big file, `read()` can exhaust memory; iteration is the idiomatic answer.

## 5. Writing

```python
with open("out.txt", "w", encoding="utf-8") as f:
    f.write("line 1\n")          # returns the number of characters written
    f.write("line 2\n")
    f.writelines(["a\n", "b\n"]) # no separators added
```

- `write()` needs a `str` (or `bytes` in binary mode) — not a list, not an int.
- The data goes into a buffer; it reaches the disk on flush/close. `with` closes → flushes.
- `f.flush()` forces it early (useful before reading the file back in the same process).

## 6. `seek` / `tell`

```python
f.seek(0)        # back to the start
pos = f.tell()   # current position
```

Text mode positions are opaque (byte offsets that may not match character counts); `seek` only
reliably supports `0`, the current position, and the end. Binary mode gives exact byte offsets.

## 7. Errors you must handle

```python
try:
    with open(path, "r", encoding="utf-8") as f:
        content = f.read()
except FileNotFoundError:
    print(f"file not found: {path}")
except PermissionError:
    print(f"no permission: {path}")
except IsADirectoryError:
    print(f"{path} is a directory")
except UnicodeDecodeError:
    print("file is not valid UTF-8")
```

`FileNotFoundError`, `PermissionError`, `IsADirectoryError` are subclasses of `OSError`.
`UnicodeDecodeError` is a `ValueError`. Catching `OSError` covers the first three in one clause.

## 8. Streams: stdin / stdout / stderr

```python
import sys

for line in sys.stdin:            # pipe input: echo "a" | python3 script.py
    print(line.rstrip("\n"))
print("normal output")            # stdout
print("error!", file=sys.stderr)  # stderr — separate stream, for diagnostics
```

Why split: stdout is data (can be piped), stderr is diagnostics (should not pollute the data).
That's the "stream management" exercise in one sentence.

## Traps

- No `encoding="utf-8"` → works on your machine, fails elsewhere.
- `"w"` when you meant `"a"` → wipes the file.
- Forgetting `\n` in `write()` → all lines glued together.
- `line` includes `\n` → comparisons fail; `rstrip("\n")`.
- Reading a 2 GB file with `read()`.
- Building a path with `"/"` and assuming the cwd — use paths relative to the script or pass them.
- Opening the same file twice for write → the second `open(..., "w")` truncates what the first wrote.
- Not handling `FileNotFoundError` in a CLI tool → traceback instead of a message.

## Defense Q&A

**Q: Why `with`?** It guarantees cleanup (close/flush) through `__enter__`/`__exit__`, even on
exceptions.

**Q: Text vs binary mode?** Text decodes/encodes and translates newlines; binary gives raw
`bytes`.

**Q: Why specify UTF-8?** The default depends on the platform/locale; explicit encoding makes
the file portable and the failure deterministic.

**Q: `read()` vs `readline()` vs iteration?** Whole file / one line / streaming; iteration is
the memory-safe default.

**Q: What does `"w"` do to an existing file?** Truncates it at open time.

**Q: What is a file descriptor?** The OS handle (an int) behind the Python file object; the
process has a limited number, so leaking them eventually breaks `open`.

**Q: How do you append without rewriting?** Mode `"a"`; writes always go to the end.

**Q: `stdout` vs `stderr`?** Data vs diagnostics; keeping them separate lets the output be piped
without error text.

**Q: How do you read a file line by line and keep the line endings?** Iterate and don't strip;
`rstrip("\n")` when you don't want them.

**Q: What exception for a missing file?** `FileNotFoundError` (subclass of `OSError`).

