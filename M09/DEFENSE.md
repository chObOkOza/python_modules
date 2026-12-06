# M09 — Cosmic Data: defense notes

What the module is really about: **Pydantic v2** — declaring data shapes once, and getting
validation, parsing and error messages for free.

| Exercise | Folder | File | Concept |
|---|---|---|---|
| ex0 | `ex0/` | `space_station.py` | `BaseModel` + `Field` constraints |
| ex1 | `ex1/` | `alien_contact.py` | `Enum` + `@model_validator(mode="after")` |
| ex2 | `ex2/` | `space_crew.py` | nested models + list of models + cross-field rules |

**Version note:** the subject requires **Pydantic v2**. `@validator` is v1 and is deprecated —
use `@model_validator(mode="after")`. Import: `from pydantic import BaseModel, Field, ValidationError, model_validator`.

Install (if missing): `python3 -m venv .venv && source .venv/bin/activate && pip install pydantic`.

---

## ex0 — `space_station.py`

### Model

| Field | Type | Constraints |
|---|---|---|
| `station_id` | str | 3–10 chars |
| `name` | str | 1–50 chars |
| `crew_size` | int | 1–20 |
| `power_level` | float | 0.0–100.0 |
| `oxygen_level` | float | 0.0–100.0 |
| `last_maintenance` | datetime | parsed from ISO string |
| `is_operational` | bool | default `True` |
| `notes` | str \| None | max 200, optional |

```python
station_id: str = Field(min_length=3, max_length=10)
crew_size: int = Field(ge=1, le=20)
power_level: float = Field(ge=0.0, le=100.0)
notes: str | None = Field(default=None, max_length=200)
```

### Demonstration

`main()` creates a valid station, prints it, then builds an invalid one
(`crew_size=25`) inside `try/except ValidationError` and prints the message.

### Expected output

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

### Pitfalls

- `crew_size: int = Field(1, le=20)` — first positional arg of `Field` is the **default**, so every
  station silently gets crew 1.
- Using `Optional[str]` without a default → field is required; `str | None = None` is what you want.
- `datetime` field given a string — Pydantic parses ISO 8601 (`"2024-01-01T10:00:00"`); other formats
  raise a validation error, which is the "Think About" question.
- Printing the whole `ValidationError` object vs `e.errors()[0]["msg"]` — the expected line is the
  bare message.

---

## ex1 — `alien_contact.py`

### Enum

```python
class ContactType(str, Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"
```

Inheriting from `str` makes the value serialise as a plain string and accept `"radio"` directly.

### Model fields

`contact_id` (5–15), `timestamp` (datetime), `location` (3–100), `contact_type` (enum),
`signal_strength` (0.0–10.0), `duration_minutes` (1–1440), `witness_count` (1–100),
`message_received` (optional, ≤500), `is_verified` (default `False`).

### Business rules — `@model_validator(mode="after")`

1. `contact_id` starts with `"AC"`.
2. `contact_type == PHYSICAL` → `is_verified` must be `True`.
3. `contact_type == TELEPATHIC` → `witness_count >= 3`.
4. `signal_strength > 7.0` → `message_received` must be set.

```python
@model_validator(mode="after")
def check_rules(self) -> "AlienContact":
    if not self.contact_id.startswith("AC"):
        raise ValueError("Contact ID must start with 'AC'")
    ...
    return self
```

`mode="after"` runs when every individual field is already valid, so you can compare fields.
**You must return `self`** — otherwise the model becomes `None`.

### Expected output

```
Alien Contact Log Validation
======================================
Valid contact report:
ID: AC_2024_001
Type: radio
Location: Area 51, Nevada
Signal: 8.5/10
Duration: 45 minutes
Witnesses: 5
Message: 'Greetings from Zeta Reticuli'
======================================
Expected validation error:
Telepathic contact requires at least 3 witnesses
```

### Pitfalls

- Raising `ValueError` inside the validator: correct — Pydantic turns it into a `ValidationError`.
- Using `assert` instead — assertions can be stripped with `python -O`, and it's bad style for input validation.
- `mode="before"` with field access — at that point fields are raw strings; `self.contact_type` may not be the enum yet.
- Enum by value: `contact_type="radio"` works; `contact_type="RADIO"` does not (case-sensitive).
- Forgetting `return self` — silent `None` model, fails much later and confusingly.

---

## ex2 — `space_crew.py`

### Models

```python
class Rank(str, Enum):
    CADET = "cadet"; OFFICER = "officer"; LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"; COMMANDER = "commander"

class CrewMember(BaseModel):
    member_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=2, max_length=50)
    rank: Rank
    age: int = Field(ge=18, le=80)
    specialization: str = Field(min_length=3, max_length=30)
    years_experience: int = Field(ge=0, le=50)
    is_active: bool = True

class SpaceMission(BaseModel):
    mission_id: str = Field(min_length=5, max_length=15)
    mission_name: str = Field(min_length=3, max_length=100)
    destination: str = Field(min_length=3, max_length=50)
    launch_date: datetime
    duration_days: int = Field(ge=1, le=3650)
    crew: list[CrewMember] = Field(min_length=1, max_length=12)
    mission_status: str = "planned"
    budget_millions: float = Field(ge=1.0, le=10000.0)
```

`list[CrewMember]` with `Field(min_length=1, max_length=12)`:
Pydantic validates each dict into a `CrewMember` automatically.

### Mission rules (`mode="after"`)

1. `mission_id` starts with `"M"`.
2. At least one `COMMANDER` or `CAPTAIN`.
3. `duration_days > 365` → at least 50% of the crew has `years_experience >= 5`.
4. All crew `is_active`.

### Expected output

```
Space Mission Crew Validation
=========================================
Valid mission created:
Mission: Mars Colony Establishment
ID: M2024_MARS
Destination: Mars
Duration: 900 days
Budget: $2500.0M
Crew size: 3
Crew members:
- Sarah Connor (commander) - Mission Command
- John Smith (lieutenant) - Navigation
- Alice Johnson (officer) - Engineering
=========================================
Expected validation error:
Mission must have at least one Commander or Captain
```

### Pitfalls

- Mutating `self.crew` inside the validator — validators may run more than once on the same model;
  don't mutate, just check.
- `rank in ("captain", "commander")` — with a `str` Enum, compare with the enum members.
- Mutable default (`crew: list = []`) — use `Field(default_factory=list)` if ever needed; here crew is required.
- Percentage rule: `>= 50%` means `experienced * 2 >= len(self.crew)`; watch integer division
  (`//` truncates and can pass a borderline crew).
- Nested errors: `ValidationError` location looks like `('crew', 2, 'age')` — good to show you can read it.

---

## Defense Q&A

**Q: `BaseModel` vs `@dataclass`?**
A dataclass stores data; `BaseModel` **validates and coerces** on construction, gives JSON
serialisation, schema generation and precise error locations.

**Q: What does `Field` add?**
Constraints (`ge`, `le`, `min_length`), defaults, aliases, descriptions. Constraints are enforced
by the core validator (Rust in v2), so they're fast.

**Q: `model_validator` vs field constraints?**
Field constraints apply to one field; a model validator sees all fields at once — needed for
cross-field rules ("telepathic needs 3 witnesses").

**Q: `mode="before"` vs `"after"`?**
`before` receives raw input (dict/str) before parsing; `after` receives the built model with real
types. Use `after` when comparing fields.

**Q: What does `ValidationError` contain?**
A list of errors: `loc` (path to the field, including list indices), `msg` (human message),
`type` (machine code), `input`. `str(e)` prints the formatted summary.

**Q: Why does Pydantic accept `"2024-01-01T10:00:00"` for a `datetime`?**
It runs type coercion/parsing per field; ISO 8601 strings, numbers for floats, `"true"`/`1` for
bools — that's why validation is stricter than plain Python typing.

**Q: Why `str, Enum`?**
The value behaves like a string for serialisation and comparisons, while the enum gives you a
closed set of allowed values with IDE autocompletion.

**Q: How does nested validation work?**
A field typed `list[CrewMember]` gets each element validated into a `CrewMember`; a failure reports
the index in `loc`. The parent model fails as a whole.

**Q: Why is `@validator` deprecated?**
v1 API; v2 replaced it with `field_validator` (single field) and `model_validator` (whole model),
with different signatures and mode handling.

---

## Resources

- Pydantic v2 docs: <https://docs.pydantic.dev/latest/>
- `Field`: <https://docs.pydantic.dev/latest/concepts/fields/>
- Validators: <https://docs.pydantic.dev/latest/concepts/validators/>
- `ValidationError`: <https://docs.pydantic.dev/latest/errors/validation_errors/>
- Enums: <https://docs.pydantic.dev/latest/concepts/types/#enums>
- Migration v1 → v2: <https://docs.pydantic.dev/latest/migration/>
