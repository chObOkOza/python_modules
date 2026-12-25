# P09 — Cosmic Data: Pydantic v2 (deep)

## What this module is really about

One sentence: **declare the shape of your data once, and let the library reject everything that
doesn't fit — before it reaches your logic.**

Without it, every function that touches incoming data repeats the same `isinstance` / range /
length checks, and each one drifts from the others. With Pydantic you write a class:

```python
class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    crew_size: int = Field(ge=1, le=20)
```

…and `SpaceStation(**payload)` either gives you a validated object or raises `ValidationError`
with a list of everything wrong. That's the whole product.

Three consequences worth saying out loud at the defense:

1. **Validation happens at the boundary** (API input, config file, DB row), not scattered inside.
2. **The model is also a parser**: `"6"` becomes `6`, `"2024-01-01T10:00:00"` becomes `datetime`.
3. **The error is structured**, not a string: `loc`, `msg`, `type`, `input` — usable by a UI or an API.

## Setup (the subject requires it)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install "pydantic>=2,<3" flake8 mypy
python3 -c "import pydantic; print(pydantic.VERSION)"   # must start with 2.
```

The subject explicitly requires **Pydantic 2.x installed with pip**, inside a virtual
environment, with `flake8` and `mypy` clean. v1 syntax (`@validator`, `class Config`) is
deprecated and will be flagged at the defense.

**Mypy note:** the snippets below use `Model(... last_maintenance="...")`. Plain
`mypy` without the Pydantic plugin reports `arg-type` for string-to-`datetime`
constructor arguments. Use `Model.model_validate({...})` (as `P09_guidance.md` now
does) for a clean plain `mypy`, or add `plugins = pydantic.mypy` to `mypy.ini`.

## 1. The mental model

```
dict / JSON / kwargs
        │
        ▼
  ┌─────────────┐   per-field: type coercion → constraints
  │  validation │   then: field_validator → model_validator(mode="after")
  └─────────────┘
        │
        ├── ok  → BaseModel instance (typed attributes)
        └── bad → ValidationError (list of errors, nothing constructed)
```

- `BaseModel` is a class whose **annotations are the schema**.
- `SpaceStation(**data)` runs validation; you never call a `validate()` method.
- If validation fails, **no object is created** — you can't accidentally use a half-built model.
- A model instance is mutable by default (`station.crew_size = 25` is *not* re-validated unless
  you enable `validate_assignment`), so treat validated input as immutable in your head.

## 2. Your first model

```python
from datetime import datetime
from pydantic import BaseModel, Field


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: str | None = Field(default=None, max_length=200)


station = SpaceStation(
    station_id="ISS001",
    name="International Space Station",
    crew_size=6,
    power_level=85.5,
    oxygen_level=92.3,
    last_maintenance="2024-01-01T10:00:00",
    notes="All systems nominal",
)
print(station.crew_size + 1)      # 7 — a real int, not a string
print(station.last_maintenance)   # 2024-01-01 10:00:00 — a real datetime
```

What Pydantic did for you:

- `"2024-01-01T10:00:00"` → `datetime` (ISO 8601 parsing);
- `85` (int) accepted for a `float` field → `85.0`;
- `notes` omitted → `None`, because it has a default;
- `crew_size` checked against `1..20`.

## 3. `Field` — the constraint toolbox

| Constraint | Applies to | Meaning |
|---|---|---|
| `min_length`, `max_length` | `str`, `list`, `dict`, `set` | length bounds |
| `ge`, `gt`, `le`, `lt` | numbers | `>=`, `>`, `<=`, `<` |
| `multiple_of` | numbers | divisibility |
| `pattern` | `str` | regex, must match |
| `default` | any | value when missing |
| `default_factory` | mutable | callable producing a fresh default |
| `description`, `title` | any | documentation + JSON schema |

**Critical gotcha:** the **first positional argument of `Field` is the default**, not a
constraint.

```python
crew: int = Field(1, le=20)      # default=1 for everyone  ← almost never what you mean
crew: int = Field(ge=1, le=20)   # required, range-checked  ← correct
```

## 4. Types you'll actually use

```python
from enum import Enum
from typing import Literal

class Rank(str, Enum):
    CADET = "cadet"
    COMMANDER = "commander"

class Model(BaseModel):
    mode: Literal["development", "production"]     # closed set of strings
    rank: Rank                                     # enum member
    tags: list[str] = Field(default_factory=list)  # mutable default done safely
    crew: list["CrewMember"]                       # nested models (list)
    when: datetime
    maybe: str | None = None                       # optional AND defaulted
```

- `str, Enum` → the value behaves like a string (serialises as `"cadet"`) but only the listed
  values are accepted.
- `Literal[...]` is lighter than an enum when you just need a closed set of strings.
- `list[X]` validates every element and reports the failing index in `loc`.
- `str | None = None` — **optional without a default is still required**. `Optional` only means
  "may be `None`", not "may be missing".

## 5. Custom rules: `@model_validator(mode="after")`

Field constraints can't compare two fields. For that you validate the whole model:

```python
from pydantic import model_validator

class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    contact_type: ContactType
    witness_count: int = Field(ge=1, le=100)
    signal_strength: float = Field(ge=0.0, le=10.0)
    message_received: str | None = Field(default=None, max_length=500)
    is_verified: bool = False

    @model_validator(mode="after")
    def check_business_rules(self) -> "AlienContact":
        if not self.contact_id.startswith("AC"):
            raise ValueError("Contact ID must start with 'AC'")
        if self.contact_type is ContactType.PHYSICAL and not self.is_verified:
            raise ValueError("Physical contact must be verified")
        if self.contact_type is ContactType.TELEPATHIC and self.witness_count < 3:
            raise ValueError("Telepathic contact requires at least 3 witnesses")
        if self.signal_strength > 7.0 and self.message_received is None:
            raise ValueError("Strong signals must include a message")
        return self
```

Rules of the game:

- `mode="after"` → every field is already validated and typed, so comparisons are safe.
- `mode="before"` → you receive the raw dict; use it only to reshape input.
- **Return `self`.** Behaviour depends on the API: in Pydantic 2.14 a constructor
  (`Model(...)`) warns and still returns the model, while `model_validate({...})` returns
  `None`; never rely on either — always return `self`.
- Raise `ValueError` (or `PydanticCustomError`) — Pydantic converts it into a `ValidationError`
  entry attached to the model, not to a field.
- Don't mutate `self` in a validator — validators can run more than once.

`@field_validator("name")` is for one field, when `Field(...)` can't express the rule (e.g. a
regex on a normalised value, or a cross-check against a constant). Signature:

```python
@field_validator("name")
@classmethod
def clean_name(cls, value: str) -> str:
    return value.strip()
```

## 6. `ValidationError` — what you actually get

```python
from pydantic import ValidationError

try:
    SpaceStation(station_id="X", crew_size=25, ...)
except ValidationError as error:
    print(error)                       # formatted multi-line summary
    for item in error.errors():
        print(item["loc"], item["msg"], item["type"])
```

Each entry:

```python
{
    "type": "less_than_equal",
    "loc": ("crew_size",),          # (field,) or ("crew", 2, "age") for nested
    "msg": "Input should be less than or equal to 20",
    "input": 25,
    "ctx": {"le": 20},
}
```

- `loc` is the **path**; nested models produce tuples like `("crew", 2, "age")`.
- `msg` is the human sentence; the subject's expected output (`Input should be less than or
  equal to 20`) is exactly `errors()[0]["msg"]`. For a `ValueError` raised in
  `@model_validator`, Pydantic 2.x may prefix it with `Value error, `; strip that prefix
  (or read `errors()[0]["ctx"]["error"]`) to print the bare sentence from the PDF.
- **All** errors are collected, not just the first — that's the difference from hand-written
  sequential `if`s.
- `str(error)` prints the nice summary; use it when the exercise says "show the validation error".

## 7. Serialization and schema

```python
station.model_dump()          # dict
station.model_dump_json()     # JSON string
SpaceStation.model_validate(data)   # dict → model (same as the constructor)
SpaceStation.model_json_schema()    # JSON Schema, useful to explain the contract
```

These are the "why Pydantic" answer: the same declaration validates input **and** documents
output.

## 8. `model_config` (optional, but good to know)

```python
from pydantic import ConfigDict

class Strict(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
```

- `extra="forbid"` → unknown keys are an error (good for config files, bad for forward
  compatibility).
- `str_strip_whitespace=True` → trims strings before constraints (careful: `"  "` becomes `""`
  and then fails `min_length`).
- `validate_assignment=True` → re-validate on attribute assignment.

## 9. The three exercises

### ex0 — `space_station.py`

Model `SpaceStation` + a `main()` that builds a valid station, prints it, then builds an invalid
one (`crew_size > 20`) inside `try/except ValidationError` and prints the message.

Expected shape:

```
Space Station Data Validation
========================================
Valid station created:
ID: ISS001
Name: International Space Station
Crew: 6 people
Power: 85.5%
Oxygen: 92.3%
Status: Operational
========================================
Expected validation error:
Input should be less than or equal to 20
```

Build order: model → valid instance → print fields with the exact labels → invalid instance in
`try/except` → print `error.errors()[0]["msg"].removeprefix("Value error, ")`.

### ex1 — `alien_contact.py`

`ContactType(str, Enum)` + `AlienContact` + the four rules in one `model_validator(mode="after")`
(see the code above). `main()` shows a valid report and one failing rule.

Expected error line: `Telepathic contact requires at least 3 witnesses`.

Order of checks matters: the first failing rule wins, so write them in the order the subject
lists them, or the evaluator gets a different message than expected.

### ex2 — `space_crew.py`

`Rank(str, Enum)`, `CrewMember`, `SpaceMission` with `crew: list[CrewMember]`
(`Field(min_length=1, max_length=12)`), and four mission rules:

```python
@model_validator(mode="after")
def check_mission(self) -> "SpaceMission":
    if not self.mission_id.startswith("M"):
        raise ValueError("Mission ID must start with 'M'")
    if not any(m.rank in (Rank.COMMANDER, Rank.CAPTAIN) for m in self.crew):
        raise ValueError("Mission must have at least one Commander or Captain")
    if self.duration_days > 365:
        experienced = sum(1 for m in self.crew if m.years_experience >= 5)
        if experienced * 2 < len(self.crew):
            raise ValueError("Long missions require 50% experienced crew")
    if not all(m.is_active for m in self.crew):
        raise ValueError("All crew members must be active")
    return self
```

Expected error line: `Mission must have at least one Commander or Captain`.

Note the `experienced * 2 < len(...)` trick: avoids float division and off-by-one at exactly 50%.

## Traps

- **v1 syntax**: `@validator`, `class Config`, `parse_obj`, `.dict()` — all deprecated in v2.
  Use `@field_validator` / `@model_validator`, `model_validate`, `model_dump`.
- `Field(1, le=20)` → default 1 (see above).
- `Optional[str]` without `= None` → required field that accepts `None`.
- `@model_validator` without `return self` → warning with `Model(...)`, but `None` with
  `model_validate({...})`; always return `self`.
- Comparing an enum to a string: `self.rank == "captain"` works for `str` enums but compare with
  the member (`Rank.CAPTAIN`) — clearer and typo-proof.
- Mutable default `crew: list = []` → shared list; use `Field(default_factory=list)`.
- A `datetime` field fed `"01/02/2024"` → `ValidationError`; Pydantic expects ISO 8601.
- `bool` coercion: `"true"`, `"yes"`, `1` accepted; `"maybe"` rejected.
- `float` field fed `"8.5"` → accepted (parsed); `int` field fed `8.7` → rejected (would lose data).
- Catching `Exception` around the constructor and printing `str(error.args)` — use
  `error.errors()[0]["msg"]` for the message, and strip the `Value error, ` prefix for
  `@model_validator` errors (`...["msg"].removeprefix("Value error, ")`).
- Nested error location: you printed the model-level message but the actual failure is at
  `("crew", 2, "age")` — read `loc`.

## Defense Q&A

**Q: Why Pydantic instead of a dataclass?** A dataclass stores; `BaseModel` validates, coerces,
serialises, and reports structured errors.

**Q: When does validation run?** At construction (`Model(**data)` / `model_validate`), not on
attribute assignment unless `validate_assignment=True`.

**Q: Field constraint vs model validator?** One field vs the whole model (cross-field rules).

**Q: `mode="before"` vs `"after"`?** Raw input vs the built, typed model.

**Q: What does `ValidationError.errors()` give you?** A list of `loc` / `msg` / `type` / `input` —
one entry per problem.

**Q: Why does `crew_size="6"` pass?** Pydantic coerces per type; strict mode
(`strict=True`) would reject it.

**Q: What is `model_dump()` for?** Converting the model back to a dict (JSON-ready), e.g. before
sending it to an API or writing to a file.

**Q: How do nested models validate?** Each element of `list[CrewMember]` is validated
recursively; failures report the index in `loc`, and the parent fails as a whole.

**Q: `str, Enum` vs plain `Enum`?** The `str` mixin makes the value serialise as a string and
compare naturally; plain `Enum` serialises as `"Rank.CAPTAIN"` in some contexts.

**Q: What happens if a validator raises `ValueError`?** Pydantic wraps it into a
`ValidationError` entry (model-level, `loc=()` for `model_validator`).

**Q: Can validators run twice?** Yes — model validators may be re-run (e.g. on `model_validate`
of an existing model); that's why they must be pure checks, not mutations.

**Q: How is this related to P02?** P09 *produces* the error; P02 *handles* it (`try/except`,
custom exceptions, messages to the user).

## Resources

- Pydantic v2 docs: <https://docs.pydantic.dev/latest/>
- Models & fields: <https://docs.pydantic.dev/latest/concepts/models/>
- Fields: <https://docs.pydantic.dev/latest/concepts/fields/>
- Validators: <https://docs.pydantic.dev/latest/concepts/validators/>
- Errors: <https://docs.pydantic.dev/latest/errors/validation_errors/>
- Conversion table: <https://docs.pydantic.dev/latest/concepts/conversion_table/>
- Serialization: <https://docs.pydantic.dev/latest/concepts/serialization/>
- v1 → v2 migration: <https://docs.pydantic.dev/latest/migration/>
- JSON Schema: <https://docs.pydantic.dev/latest/concepts/json_schema/>
