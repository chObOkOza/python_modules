# M10 — FuncMage: defense notes

What the module is really about: **functions as values** — passed, returned, stored,
wrapped. Everything else (decorators, closures, `functools`) follows from that one idea.

| Exercise | Folder | File | Concept |
|---|---|---|---|
| ex0 | `ex0/` | `lambda_spells.py` | `lambda` + `sorted` / `filter` / `map` / `max` |
| ex1 | `ex1/` | `higher_magic.py` | higher-order functions (take/return functions) |
| ex2 | `ex2/` | `scope_mysteries.py` | closures + `nonlocal` |
| ex3 | `ex3/` | `functools_artifacts.py` | `reduce`, `partial`, `lru_cache`, `singledispatch` |
| ex4 | `ex4/` | `decorator_mastery.py` | decorators (plain + parameterised), `@staticmethod` |

Forbidden: external libraries, file I/O, `eval`/`exec`, global variables.

---

## ex0 — `lambda_spells.py`

```python
def artifact_sorter(artifacts: list[dict]) -> list[dict]      # sorted by 'power', descending
def power_filter(mages: list[dict], min_power: int) -> list[dict]
def spell_transformer(spells: list[str]) -> list[str]         # "* name *"
def mage_stats(mages: list[dict]) -> dict                     # max/min/avg power, avg round 2
```

Rules: use `lambda` for the transformations — no `def` for the little operations.

```python
sorted(artifacts, key=lambda a: a["power"], reverse=True)
list(filter(lambda m: m["power"] >= min_power, mages))
list(map(lambda s: f"* {s} *", spells))
```

`mage_stats` with lambdas:

```python
{
    "max_power": max(mages, key=lambda m: m["power"])["power"],
    "min_power": min(mages, key=lambda m: m["power"])["power"],
    "avg_power": round(sum(m["power"] for m in mages) / len(mages), 2),
}
```

### Expected output

```
Testing artifact sorter...
Fire Staff (92 power) comes before Crystal Orb (85 power)
Testing spell transformer...
* fireball * * heal * * shield *
```

### Pitfalls

- `sorted(..., key=lambda a: a["power"])` without `reverse=True` — ascending order.
- `filter` returns an iterator in Python 3 — wrap with `list()` if the caller expects a list.
- Empty list in `mage_stats` → `ZeroDivisionError`; the subject says "handle exceptions gracefully",
  so return zeros or raise a clear error. Decide and be ready to justify it.

---

## ex1 — `higher_magic.py`

Four functions that **return functions**:

```python
def spell_combiner(spell1, spell2) -> callable        # returns fn(*a) -> (spell1(*a), spell2(*a))
def power_amplifier(base_spell, multiplier) -> callable  # returns fn(*a) -> base_spell(*a) * multiplier
def conditional_caster(condition, spell) -> callable  # returns fn(*a) -> spell(*a) or "Spell fizzled"
def spell_sequence(spells: list[callable]) -> callable
```

```python
def spell_combiner(spell1, spell2):
    def combined(*args, **kwargs):
        return spell1(*args, **kwargs), spell2(*args, **kwargs)
    return combined
```

`*args, **kwargs` is the important detail: the returned function must accept whatever the inner
spells need, without knowing it in advance.

### Expected output

```
Testing spell combiner...
Combined spell result: Fireball hits Dragon, Heals Dragon
Testing power amplifier...
Original: 10, Amplified: 30
```

### Pitfalls

- Returning the result instead of a function — the signature says `-> callable`.
- Closure capturing the loop variable (`for s in spells: ...`) — late binding; bind with a default
  argument (`def f(s=s)`) or rebuild the list.
- `conditional_caster` checking the condition once at creation instead of on every call.

---

## ex2 — `scope_mysteries.py`

```python
def mage_counter() -> callable                  # 1, 2, 3, ...
def spell_accumulator(initial_power: int) -> callable
def enchantment_factory(enchantment_type: str) -> callable
def memory_vault() -> dict[str, callable]       # {"store": fn, "recall": fn}
```

```python
def mage_counter():
    count = 0
    def counter():
        nonlocal count          # without this: UnboundLocalError
        count += 1
        return count
    return counter
```

`memory_vault` keeps a private dict in the closure — that's the "private state" story.

### Expected output

```
Testing mage counter...
Call 1: 1
Call 2: 2
Call 3: 3
Testing enchantment factory...
Flaming Sword
Frozen Shield
```

### Pitfalls

- `count += 1` without `nonlocal` → `UnboundLocalError: cannot access local variable 'count'`.
- Creating the dict *outside* `memory_vault` → shared state between vaults; it must be inside.
- Two counters sharing state — each call of `mage_counter()` must create a fresh cell; verify with
  `c1, c2 = mage_counter(), mage_counter()`.

---

## ex3 — `functools_artifacts.py`

```python
def spell_reducer(spells: list[int], operation: str) -> int
def partial_enchanter(base_enchantment: callable) -> dict[str, callable]
def memoized_fibonacci(n: int) -> int
def spell_dispatcher() -> callable
```

- `reduce` with `operator.add/mul/max/min`, selected by the `operation` string.
- `partial(base_enchantment, power=50, element="fire")` etc.
- `@lru_cache(maxsize=None)` **on the recursive function itself**:

```python
@lru_cache(maxsize=None)
def fib(n: int) -> int:
    return n if n < 2 else fib(n - 1) + fib(n - 2)
```

- `singledispatch`:

```python
@singledispatch
def cast(spell): return "Unknown spell"

@cast.register
def _(spell: int): return f"Damage spell: {spell}"

@cast.register
def _(spell: str): return f"Enchantment: {spell}"
```

### Expected output

```
Testing spell reducer...
Sum: 100
Product: 240000
Max: 40
Testing memoized fibonacci...
Fib(10): 55
Fib(15): 610
```

### Pitfalls

- Decorating a wrapper instead of the recursive `fib` → no caching benefit (the recursion bypasses the cache).
- `singledispatch` dispatches on the **first argument's type**; a method inside a class needs
  `@method.register`, not the plain decorator.
- `partial` with positional arguments where the base function expects keywords — pass keywords.
- `reduce` on an empty list without `initial` → `TypeError`.

---

## ex4 — `decorator_mastery.py`

```python
def spell_timer(func) -> callable
def power_validator(min_power: int) -> callable     # decorator FACTORY: 3 levels
def retry_spell(max_attempts: int) -> callable      # decorator FACTORY: 3 levels
class MageGuild:
    @staticmethod
    def validate_mage_name(name: str) -> bool
    def cast_spell(self, spell_name: str, power: int) -> str   # decorated with power_validator(10)
```

The shape that trips everyone up — a decorator **with arguments** is a function returning a
decorator:

```python
def power_validator(min_power: int):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            if args[-1] < min_power:          # power is the last positional arg
                return "Insufficient power for this spell"
            return func(*args, **kwargs)
        return wrapper
    return decorator
```

`spell_timer` needs `time.perf_counter()` around the call and prints the two lines
(the subject shows `0.101` — formatting to 3 decimals is fine).

### Expected output

```
Testing spell timer...
Casting fireball...
Spell completed in 0.101 seconds
Result: Fireball cast!
Testing MageGuild...
True
False
Successfully cast Lightning with 15 power
Insufficient power for this spell
```

### Pitfalls

- Forgetting `@functools.wraps(func)` — `func.__name__` becomes `wrapper`, and the defense asks about it.
- `args[0]` instead of the power argument when the decorated function is a **method**
  (`args = (self, spell_name, power)`).
- `retry_spell` off-by-one: `for attempt in range(1, max_attempts + 1)`.
- `@staticmethod` missing — then `MageGuild.validate_mage_name("x")` raises `TypeError`.
- Catching bare `except:` in retry — catch `Exception`.

---

## Defense Q&A

**Q: What does "functions are first-class" mean?**
They're values: assignable to names, stored in lists/dicts, passed as arguments, returned,
compared. `f = print` then `f("x")` works.

**Q: When is `lambda` better than `def`?**
Short, throwaway transformations passed inline (`key=`, `map`, `filter`). Anything named,
reused, or multi-line should be `def` — the subject forbids `def` only for the tiny operations.

**Q: How does a closure work?**
The inner function keeps a reference to the outer function's variables (cells in
`__closure__`). They survive after the outer returns; `nonlocal` allows rebinding them.

**Q: Why `nonlocal`?**
Assignment inside the inner function otherwise creates a *new local*; `nonlocal` says
"rebind the enclosing variable".

**Q: `functools.reduce` vs a loop?**
Reduce expresses "fold a sequence into one value" without mutable accumulator state;
`reduce(f, xs, initial)` is the general form.

**Q: What does `lru_cache` require and what's the catch?**
Hashable arguments; unbounded cache (`maxsize=None`) grows forever — fine for a demo,
a memory leak in production.

**Q: `singledispatch` vs `isinstance` chains?**
It moves dispatch into a registry keyed by type: adding a type = registering a function,
no edit to the core. Same idea as the Strategy pattern, resolved by type instead of by object.

**Q: Decorator vs decorator factory?**
`@dec` receives the function; `@dec(arg)` first receives the argument and returns a decorator.
That's why the parameterised one has three nesting levels.

**Q: Why `functools.wraps`?**
Copies `__name__`, `__doc__`, `__module__`, `__annotations__` onto the wrapper, so introspection,
logging and docs still see the original function.

**Q: `@staticmethod` vs instance method?**
Static: no `self`, no access to instance/class state — a plain function namespaced in the class.
Instance method: receives `self`. (`@classmethod` receives `cls` — not required here.)

---

## Resources

- Functional HOWTO: <https://docs.python.org/3/howto/functional.html>
- `lambda`: <https://docs.python.org/3/tutorial/controlflow.html#lambda-expressions>
- Closures & `nonlocal`: <https://docs.python.org/3/reference/executionmodel.html#binding-of-names>
- `functools`: <https://docs.python.org/3/library/functools.html>
- `operator`: <https://docs.python.org/3/library/operator.html>
- Decorators (Real Python): <https://realpython.com/primer-on-python-decorators/>
- `lru_cache`: <https://docs.python.org/3/library/functools.html#functools.lru_cache>
- `singledispatch`: <https://docs.python.org/3/library/functools.html#functools.singledispatch>
