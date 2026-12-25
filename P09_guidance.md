# P09 — Cosmic Data: Pydantic v2 — przewodnik do przepisywania

Ten plik jest skrótem do **czytania i przepisywania**. Głębsze tło, pytania
na obronę i pułapki są w `P09_DEFENSE.md` (w katalogu `M2/Python_Modules`);
wymagania pochodzą z `P09.pdf`.

Projekt ma **3 pliki** w osobnych katalogach (PDF v3.0):

```text
P09/
|-- ex0/
|   `-- space_station.py
|-- ex1/
|   `-- alien_contact.py
`-- ex2/
    `-- space_crew.py
```

Venv zrób w `P09/.venv` i uruchamiaj komendy z `P09/`.

Pydantic jest zainstalowany **w venv**, w wersji **2.x**:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install "pydantic>=2,<3" flake8 mypy
python3 -c "import pydantic; print(pydantic.VERSION)"
```

Musi wypisać `2.x.x`. Nie używaj Pydantic 1.x ani starych dekoratorów
`@validator` / `class Config` — w Pydantic v2 są przestarzałe.

> **Mypy i `model_validate`:** w kodzie poniżej buduję modele przez
> `Model.model_validate({...})`, bo dane wejściowe to dict/JSON. Dzięki
> temu `last_maintenance="..."` jest stringiem w danych wejściowych, a
> Pydantic konwertuje go na `datetime`. Plain `mypy` (bez pluginu) jest
> wtedy czysty. Jeśli wolisz konstruktor `Model(...)`, przy stringach dat
> plain `mypy` zgłosi `arg-type`; dodaj wtedy `mypy.ini` z
> `plugins = pydantic.mypy` albo `# type: ignore[arg-type]`.

## 0. Model mentalny

```text
dict / JSON / kwargs
        |
        v
  BaseModel: sprawdza typy i Field(...)
        |
        v
  @model_validator(mode="after"): reguły między polami
        |
        +-- OK  -> gotowy obiekt z typed atrybutami
        `-- zle -> ValidationError (obiekt nie powstaje)
```

Trzy rzeczy do zapamiętania:

- **`BaseModel` to schemat + walidacja.** Adnotacje typów opisują pola.
- **`Field(...)` nakłada ograniczenia** (`min_length`, `ge`, `le`, ...).
- **`@model_validator(mode="after")`** sprawdza reguły, których nie da się
  wyrazić pojedynczym `Field`; musi zwrócić `self`.

`ValidationError.errors()` zwraca listę słowników z `loc`, `msg`, `type`,
`input`. Do outputu bierzemy pierwszy błąd i usuwamy prefiks
`"Value error, "` z modelowego walidatora (Pydantic 2.x dodaje go do
`msg` przy `raise ValueError` w `@model_validator`).

---

# 1. Ex0 — `space_station.py`

## Kod

```python
from datetime import datetime

from pydantic import BaseModel, Field, ValidationError


class SpaceStation(BaseModel):
    station_id: str = Field(min_length=3, max_length=10)
    name: str = Field(min_length=1, max_length=50)
    crew_size: int = Field(ge=1, le=20)
    power_level: float = Field(ge=0.0, le=100.0)
    oxygen_level: float = Field(ge=0.0, le=100.0)
    last_maintenance: datetime
    is_operational: bool = True
    notes: str | None = Field(default=None, max_length=200)


def show_station(station: SpaceStation) -> None:
    print(f"ID: {station.station_id}")
    print(f"Name: {station.name}")
    print(f"Crew: {station.crew_size} people")
    print(f"Power: {station.power_level}%")
    print(f"Oxygen: {station.oxygen_level}%")
    status = "Operational" if station.is_operational else "Offline"
    print(f"Status: {status}")


def main() -> None:
    print("Space Station Data Validation")
    print("=" * 40)
    station = SpaceStation.model_validate({
        "station_id": "ISS001",
        "name": "International Space Station",
        "crew_size": 6,
        "power_level": 85.5,
        "oxygen_level": 92.3,
        "last_maintenance": "2024-01-15T10:30:00",
    })
    print("Valid station created:")
    show_station(station)
    print("=" * 40)
    print("Expected validation error:")
    try:
        SpaceStation.model_validate({
            "station_id": "ISS001",
            "name": "International Space Station",
            "crew_size": 25,
            "power_level": 85.5,
            "oxygen_level": 92.3,
            "last_maintenance": "2024-01-15T10:30:00",
        })
    except ValidationError as error:
        print(error.errors()[0]["msg"].removeprefix("Value error, "))


if __name__ == "__main__":
    main()
```

## Co się dzieje

- `last_maintenance` jest `datetime`, ale podajesz string ISO
  `"2024-01-15T10:30:00"` — Pydantic konwertuje go na `datetime`.
- `is_operational` ma default `True`; nie musisz go podawać.
- `notes` jest opcjonalne: `str | None` + `Field(default=None, ...)`.
- `crew_size=25` łamie `le=20`; `SpaceStation` nie powstaje, leci
  `ValidationError`.
- `error.errors()[0]["msg"]` daje dokładnie
  `Input should be less than or equal to 20`.

## Oczekiwany output

```text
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

---

# 2. Ex1 — `alien_contact.py`

## Kod

```python
from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field, ValidationError, model_validator


class ContactType(str, Enum):
    RADIO = "radio"
    VISUAL = "visual"
    PHYSICAL = "physical"
    TELEPATHIC = "telepathic"


class AlienContact(BaseModel):
    contact_id: str = Field(min_length=5, max_length=15)
    timestamp: datetime
    location: str = Field(min_length=3, max_length=100)
    contact_type: ContactType
    signal_strength: float = Field(ge=0.0, le=10.0)
    duration_minutes: int = Field(ge=1, le=1440)
    witness_count: int = Field(ge=1, le=100)
    message_received: str | None = Field(default=None, max_length=500)
    is_verified: bool = False

    @model_validator(mode="after")
    def validate_rules(self) -> "AlienContact":
        if not self.contact_id.startswith("AC"):
            raise ValueError("Contact ID must start with 'AC'")
        if self.contact_type is ContactType.PHYSICAL and not self.is_verified:
            raise ValueError("Physical contact must be verified")
        if (
            self.contact_type is ContactType.TELEPATHIC
            and self.witness_count < 3
        ):
            raise ValueError(
                "Telepathic contact requires at least 3 witnesses"
            )
        if self.signal_strength > 7.0 and self.message_received is None:
            raise ValueError("Strong signals must include a message")
        return self


def show_contact(contact: AlienContact) -> None:
    print(f"ID: {contact.contact_id}")
    print(f"Type: {contact.contact_type.value}")
    print(f"Location: {contact.location}")
    print(f"Signal: {contact.signal_strength}/10")
    print(f"Duration: {contact.duration_minutes} minutes")
    print(f"Witnesses: {contact.witness_count}")
    print(f"Message: '{contact.message_received}'")


def main() -> None:
    print("Alien Contact Log Validation")
    print("=" * 38)
    contact = AlienContact.model_validate({
        "contact_id": "AC_2024_001",
        "timestamp": "2024-01-15T12:00:00",
        "location": "Area 51, Nevada",
        "contact_type": ContactType.RADIO,
        "signal_strength": 8.5,
        "duration_minutes": 45,
        "witness_count": 5,
        "message_received": "Greetings from Zeta Reticuli",
    })
    print("Valid contact report:")
    show_contact(contact)
    print("=" * 38)
    print("Expected validation error:")
    try:
        AlienContact.model_validate({
            "contact_id": "AC_2024_002",
            "timestamp": "2024-01-16T12:00:00",
            "location": "Roswell, New Mexico",
            "contact_type": ContactType.TELEPATHIC,
            "signal_strength": 5.0,
            "duration_minutes": 30,
            "witness_count": 1,
            "message_received": "Heard in my head",
        })
    except ValidationError as error:
        print(error.errors()[0]["msg"].removeprefix("Value error, "))


if __name__ == "__main__":
    main()
```

## Co się dzieje

- `ContactType(str, Enum)` — wartości to `"radio"`, `"visual"`, `"physical"`,
  `"telepathic"`. Wypisujesz `.value`, żeby dostać `radio`, a nie
  `ContactType.RADIO`.
- `timestamp` znowu jest stringiem ISO konwertowanym na `datetime`.
- Reguły `model_validator` sprawdzają:
  1. `contact_id` zaczyna się od `AC`,
  2. `physical` musi mieć `is_verified=True`,
  3. `telepathic` wymaga co najmniej 3 świadków,
  4. `signal_strength > 7.0` wymaga `message_received`.
- Kolejność ma znaczenie: **pierwsza złamana reguła** daje komunikat.
- `return self` jest obowiązkowe. W Pydantic 2.14 przy konstruktorze
  `Model(...)` brak `return self` daje warning i model wraca, ale przy
  `model_validate({...})` zwraca `None` bez ostrzeżenia. Nie polegaj na
  żadnym z tych zachowań — zawsze zwracaj `self`.
- `witness_count=1` przy `TELEPATHIC` daje:
  `Telepathic contact requires at least 3 witnesses`.

## Oczekiwany output

```text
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

---

# 3. Ex2 — `space_crew.py`

## Kod

```python
from datetime import datetime
from enum import Enum

from pydantic import BaseModel, Field, ValidationError, model_validator


class Rank(str, Enum):
    CADET = "cadet"
    OFFICER = "officer"
    LIEUTENANT = "lieutenant"
    CAPTAIN = "captain"
    COMMANDER = "commander"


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

    @model_validator(mode="after")
    def validate_mission(self) -> "SpaceMission":
        if not self.mission_id.startswith("M"):
            raise ValueError("Mission ID must start with 'M'")
        if not any(
            member.rank in (Rank.COMMANDER, Rank.CAPTAIN)
            for member in self.crew
        ):
            raise ValueError(
                "Mission must have at least one Commander or Captain"
            )
        if self.duration_days > 365:
            experienced = sum(
                1
                for member in self.crew
                if member.years_experience >= 5
            )
            if experienced * 2 < len(self.crew):
                raise ValueError(
                    "Long missions require 50% experienced crew"
                )
        if not all(member.is_active for member in self.crew):
            raise ValueError("All crew members must be active")
        return self


def show_mission(mission: SpaceMission) -> None:
    print(f"Mission: {mission.mission_name}")
    print(f"ID: {mission.mission_id}")
    print(f"Destination: {mission.destination}")
    print(f"Duration: {mission.duration_days} days")
    print(f"Budget: ${mission.budget_millions:.1f}M")
    print(f"Crew size: {len(mission.crew)}")
    print("Crew members:")
    for member in mission.crew:
        print(
            f"- {member.name} ({member.rank.value}) - "
            f"{member.specialization}"
        )


def main() -> None:
    print("Space Mission Crew Validation")
    print("=" * 41)
    mission = SpaceMission.model_validate({
        "mission_id": "M2024_MARS",
        "mission_name": "Mars Colony Establishment",
        "destination": "Mars",
        "launch_date": "2024-01-15T10:00:00",
        "duration_days": 900,
        "budget_millions": 2500.0,
        "crew": [
            CrewMember(
                member_id="CM001",
                name="Sarah Connor",
                rank=Rank.COMMANDER,
                age=40,
                specialization="Mission Command",
                years_experience=10,
            ),
            CrewMember(
                member_id="CM002",
                name="John Smith",
                rank=Rank.LIEUTENANT,
                age=35,
                specialization="Navigation",
                years_experience=7,
            ),
            CrewMember(
                member_id="CM003",
                name="Alice Johnson",
                rank=Rank.OFFICER,
                age=30,
                specialization="Engineering",
                years_experience=3,
            ),
        ],
    })
    print("Valid mission created:")
    show_mission(mission)
    print("=" * 41)
    print("Expected validation error:")
    try:
        SpaceMission.model_validate({
            "mission_id": "M2024_MARS",
            "mission_name": "Bad Crew Mission",
            "destination": "Mars",
            "launch_date": "2024-01-15T10:00:00",
            "duration_days": 100,
            "budget_millions": 100.0,
            "crew": [
                CrewMember(
                    member_id="CM004",
                    name="Bob Pilot",
                    rank=Rank.OFFICER,
                    age=30,
                    specialization="Pilot",
                    years_experience=2,
                ),
            ],
        })
    except ValidationError as error:
        print(error.errors()[0]["msg"].removeprefix("Value error, "))


if __name__ == "__main__":
    main()
```

## Co się dzieje

- `Rank(str, Enum)` — pozycje: cadet, officer, lieutenant, captain,
  commander.
- `crew: list[CrewMember]` — Pydantic waliduje **każdy element** listy
  rekurencyjnie; błędne pole w `CrewMember` daje `ValidationError`.
- `Field(min_length=1, max_length=12)` na `crew` pilnuje liczby członków.
- Reguły `SpaceMission`:
  1. `mission_id` zaczyna się od `M`,
  2. co najmniej jeden `COMMANDER` lub `CAPTAIN`,
  3. misja > 365 dni wymaga co najmniej 50% doświadczonych (5+ lat),
  4. wszyscy `is_active`.
- `experienced * 2 < len(self.crew)` to porównanie „mniej niż 50%”
  bez dzielenia i zaokrągleń.
- Misja 900 dni z 3 osobami: Sarah (10) i John (7) są doświadczeni, więc
  2 z 3 = 66% — przechodzi.
- Nieprawidłowa misja bez commander/captain daje:
  `Mission must have at least one Commander or Captain`.

## Oczekiwany output

```text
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

---

# 4. Pułapki P09

- `Field(1, le=20)` ustawia **default=1**, a nie zakres. Do zakresu:
  `Field(ge=1, le=20)`.
- `str | None = None` — opcjonalne i ma default. `str | None` bez `= None`
  nadal jest wymagane.
- `@model_validator` musi zwrócić `self`.
- Nie używaj `@validator` — to Pydantic v1. Używaj `@model_validator`
  (albo `@field_validator` dla jednego pola).
- `error.errors()[0]["msg"]` to komunikat; przy modelowym `ValueError`
  Pydantic 2.x dokleja `"Value error, "` — użyj
  `.removeprefix("Value error, ")`, jeśli chcesz gołe brzmienie z PDF-a.
  `str(error)` to wielolinijkowe podsumowanie.
- Pydantic konwertuje `"6"` na `6` i `"2024-01-15T..."` na `datetime`;
  zły format → `ValidationError`.
- `bool` jest podklasą `int`, ale Pydantic ma własną konwersję booli.
- `validate_assignment` domyślnie wyłączone — przypisanie po utworzeniu
  obiektu nie jest ponownie walidowane.
- Enum porównuj przez `Rank.COMMANDER`, nie przez string `"commander"`.

# 5. Minimum na obronę

- **Po co Pydantic?** Walidacja i konwersja na granicy systemu; model jest
  jednocześnie schematem i parserem.
- **Co daje `Field`?** Ograniczenia per pole: długość, zakres, default.
- **Kiedy `model_validator`?** Gdy reguła dotyczy kilku pól naraz.
- **Co zwraca `errors()`?** Listę błędów z `loc`, `msg`, `type`, `input`.
- **Dlaczego `model_validator(mode="after")`?** Pola są już sprawdzone i
  mają właściwe typy.
- **Co się dzieje przy błędzie?** Obiekt nie powstaje; leci
  `ValidationError`.
- **Czym różni się `mypy` od Pydantic?** `mypy` sprawdza statycznie,
  Pydantic waliduje dane w runtime.

---

# 6. Pytania z niebieskich ramek PDF-a

### 1. „Think About: How does Pydantic’s automatic type conversion work? What happens when you pass a string timestamp to a datetime field?”

**Odpowiedź:** Pydantic przy walidacji próbuje bezpiecznie przekonwertować
zgodne dane wejściowe na typ pola (`type coercion`). `"6"` → `6`,
`"8.5"` → `8.5`, a string ISO `"2024-01-15T10:30:00"` → obiekt
`datetime.datetime`. Jeśli format jest niepoprawny, np. `"wczoraj"`, leci
`ValidationError`, a nie string zostawiony w polu. W trybie `strict=True`
konwersja jest wyłączona.

### 2. „Advanced Tip: The @model_validator decorator allows you to validate the entire model after all fields have been validated. Remember to return self at the end of your validator function.”

**Odpowiedź:** `@model_validator(mode="after")` uruchamia się **po**
walidacji pól, więc w `self` masz już właściwe typy i możesz porównywać
pola. Reguły zwykle kończą `return self`. Bez tego Pydantic przy
`Model(...)` ostrzega, a przy `model_validate({...})` zwraca `None` —
zawsze zwracaj `self`. `raise ValueError(...)` w walidatorze jest
łapany przez Pydantic i zamieniany na `ValidationError` na poziomie modelu
(`loc` jest pusty), a nie na poziomie konkretnego pola.

### 3. „Think About: How does Pydantic handle validation of nested models? What happens when a CrewMember fails validation within a SpaceMission?”

**Odpowiedź:** pole `crew: list[CrewMember]` jest walidowane
**rekurencyjnie** — każdy element listy jest osobnym `CrewMember`. Jeśli
jeden członek ma błąd, cała `SpaceMission` nie powstaje; dostajesz jeden
`ValidationError` z błędami zebranymi z wszystkich elementów, a `loc`
wskazuje ścieżkę, np. `("crew", 2, "age")`. Rodzic (misja) też jest
odrzucany; walidacja nie działa tylko na fragmencie.

---

# 7. Dodatkowe pytania (P09)

- **Pydantic vs dataclass?** Dataclass przechowuje dane; `BaseModel`
  waliduje, konwertuje, serializuje i daje strukturalne błędy.
- **Field vs model_validator?** `Field` ogranicza pojedyncze pole;
  `model_validator` sprawdza reguły między polami.
- **`mode="before"` vs `"after"`?** `before` dostaje surowe dane i służy do
  przekształcania; `after` dostaje już zbudowany, typowany model.
- **Dlaczego `Field(1, le=20)` jest pułapką?** Pierwszy argument to
  **default**, nie `ge`; do zakresu użyj `Field(ge=1, le=20)`.
- **Czy `str | None` jest opcjonalne?** Samo `str | None` oznacza „może być
  `None`”, ale bez `= None` pole nadal jest wymagane. Dopiero
  `str | None = None` jest opcjonalne.
- **Po co `model_dump()`?** Zamienia model z powrotem na dict; `model_dump_json()`
  daje JSON. `model_validate(data)` to walidacja z dictu.
- **Czym różni się Pydantic v1 od v2?** v1 używa `@validator`/`class Config`,
  v2 używa `@field_validator`/`@model_validator`/`ConfigDict`.
- **Czy przypisanie po utworzeniu obiektu jest walidowane?** Domyślnie nie;
  włączysz to przez `validate_assignment=True`.
- **Co zwraca `errors()`?** Listę słowników z `loc`, `msg`, `type`, `input`.
- **Po co `Enum` zamiast `str`?** Zamyka zestaw wartości; literówka daje
  `ValidationError`, a wartość jest typowana.

---

# 8. Ewaluacja / co pokazać na żywo

```bash
cd ~/Documents/42Warsaw/M2/PythonEnd/P09
python3 ex0/space_station.py
python3 ex1/alien_contact.py
python3 ex2/space_crew.py
flake8 ex0/space_station.py ex1/alien_contact.py ex2/space_crew.py
mypy ex0/space_station.py ex1/alien_contact.py ex2/space_crew.py
```

Na żywo możesz pokazać:

1. `SpaceStation(crew_size=25)` → `ValidationError`, komunikat
   `Input should be less than or equal to 20`.
2. `SpaceStation(last_maintenance="wczoraj")` → błąd konwersji daty.
3. `AlienContact(contact_type=ContactType.TELEPATHIC, witness_count=1)` →
   `Telepathic contact requires at least 3 witnesses`.
4. `SpaceMission` z `CrewMember` o złym wieku → błąd z `loc`
   `("crew", 0, "age")`.
5. Dorzuć nowe `Field`, np. `min_length` do `name`, i pokaż, że stary
   poprawny obiekt przestaje przechodzić.
6. Zmień kolejność reguł w `model_validator` i pokaż, że zmienia się
   pierwszy komunikat — to dlatego kolejność ma znaczenie.

