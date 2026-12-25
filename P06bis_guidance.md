# P06bis — Code Nexus: kompletny przewodnik po projekcie

> **Notatki do obrony:** [P06bis_DEFENSE.md](P06bis_DEFENSE.md) — pełne
> odpowiedzi na pytania z niebieskich ramek, rozszerzone Q&A i live taski
> oparte na kodzie z `PythonEnd/P06bis`.

## Streszczenie projektu (przeczytaj najpierw)

**Code Nexus** to projekt o architekturze abstrakcyjnej w Pythonie. Uczysz się
projektować system, w którym jeden workflow obsługuje wiele typów danych i
zachowań, nie sprawdzając ich konkretnych klas.

Budujesz pięć rzeczy:

1. **ex0 — Data Processor:** abstrakcyjna hierarchia `DataProcessor` oraz
   `NumericProcessor`, `TextProcessor`, `LogProcessor`.
2. **ex1 — Polymorphic Processing:** `DataStream`, który routuje dowolne
   dane do pierwszego procesora, który je akceptuje.
3. **ex2 — Data Pipeline:** `Protocol` `ExportPlugin` oraz pluginy CSV/JSON;
   `DataStream.output_pipeline`.
4. **ex3 — Entity Factories and Capabilities:** `Creature`, abstract factory,
   `TransformCapability` jako zdolność niezależna od `Creature`.
5. **ex4 — Abstract Strategy:** `BattleStrategy`, `NormalStrategy`,
   `AggressiveStrategy` i turniej, który nie zna konkretnych rodzin encji.

Najważniejsza myśl: **decyzja „co zrobić z obiektem” ma być podejmowana przez
polimorfizm, a nie przez `if isinstance(...)` rozsiane po całym kodzie**.
`isinstance` pojawia się tylko tam, gdzie PDF wprost pozwala — w strategii
sprawdzającej zdolność.

**Kontrakt:** Python 3.10+, `flake8`, pełne adnotacje typów, `mypy`, wyjątki
chroniące strumienie danych. Dozwolone importy: `abc`, `typing`; biblioteki
zewnętrzne zabronione. Wbudowane funkcje poza `eval()`/`exec()` są dozwolone.
Ex0–ex2 to pojedyncze pliki w rootcie, każdy rozwija poprzedni. Ex3 i ex4 to
pakiety z obowiązkowym `__init__.py`; skrypty testowe leżą w rootcie.

---

## 1. Co dokładnie oddajesz

```text
.
|-- data_processor.py
|-- data_stream.py
|-- data_pipeline.py
|-- ex3
|   |-- __init__.py
|   `-- (wszystkie potrzebne pliki)
|-- battle.py
|-- capacitor.py
|-- ex4
|   |-- __init__.py
|   `-- (wszystkie potrzebne pliki)
`-- tournament.py
```

Ex0–ex2 są **samodzielne**: nie importuj `data_processor` do `data_stream`;
skopiuj klasy i rozwijaj plik. PDF mówi „single files at the root, each one
improving on the previous”. Dzięki temu każdy plik można uruchomić osobno.

Ex3/ex4 są pakietami i importują się nawzajem (ex4 korzysta z typów z ex3).
`ex3/__init__.py` i `ex4/__init__.py` są obowiązkowe.

---

## 2. Zasady i pułapki kontraktu

- `data_processor.py` — ex0; `data_stream.py` — ex1; `data_pipeline.py` — ex2.
- `battle.py` i `capacitor.py` — testy ex3; `tournament.py` — test ex4.
- `ex3` wystawia **fabryki**, nie konkretne encje. Konkretne klasy mogą być
  w podmodułach, ale nie w interfejsie `ex3.Flameling`.
- `ex4` wystawia strategie; turniej importuje je z `ex4`.
- Nie używaj `json`, `csv`, `dataclasses`, `enum` itd. — dozwolone importy to
  `abc` i `typing`. CSV/JSON buduj ręcznie.
- Nie używaj `eval()`/`exec()`.
- Wyjątki mają chronić strumień: błędny element nie może wywalić całego
  `DataStream`; ale bezpośrednie `ingest` z złymi danymi **ma** rzucić wyjątek.
- `mypy` ma być czyste poza celowym warningiem w ex0 przy wywołaniu
  `ingest` bez walidacji. Nie wyciszaj go bez wyjaśnienia.

---

## 3. Mapa mentalna

### ABC

`ABC` + `@abstractmethod` tworzą klasę, której nie można utworzyć, dopóki
wszystkie abstrakcyjne metody nie zostaną nadpisane. To jest kontrakt:
„każdy `DataProcessor` umie `validate` i `ingest`”.

### Protocol

`Protocol` to typing strukturalny: klasa nie musi dziedziczyć, wystarczy, że
ma metodę o właściwym kształcie. Dlatego plugin CSV/JSON nie musi dziedziczyć
po `ExportPlugin`; `DataStream` tylko wywołuje `plugin.process_output(...)`.

### Polimorfizm

`DataStream` trzyma `list[DataProcessor]`. Wywołuje `validate` i `ingest` na
każdym obiekcie przez wspólny interfejs. Nie wie, czy to `NumericProcessor`,
czy `LogProcessor` — i o to chodzi.

### Fabryka abstrakcyjna

`CreatureFactory` deklaruje `create_base`/`create_evolved`. Klient dostaje
fabrykę i tworzy encje, nie znając konkretnych klas. `FlameFactory` zwraca
`Flameling`/`Pyrodon`, `TransformCreatureFactory` — `Shiftling`/`Morphagon`.

### Capability

`TransformCapability` to zdolność, nie typ encji. Nie dziedziczy po
`Creature`. Encja może dziedziczyć po obu: `Shiftling(Creature,
TransformCapability)`. Dzięki temu nie zmuszasz każdej encji do posiadania
`transform`/`revert`.

### Strategy

`BattleStrategy` decyduje, jak walczyć. `NormalStrategy` po prostu atakuje;
`AggressiveStrategy` sprawdza `isinstance(entity, TransformCapability)`,
transformuje, atakuje i wraca. Turniej nie zna rodzin — zna tylko strategię.

---

## 4. Ex0 — Data Processor

### Wymagane klasy

- `DataProcessor(ABC)`:
  - `validate(self, data: Any) -> bool` — abstrakcyjna;
  - `ingest(self, data: Any) -> None` — abstrakcyjna;
  - `output(self) -> tuple[int, str]` — konkretna.
- `NumericProcessor`, `TextProcessor`, `LogProcessor` — dziedziczą i
  nadpisują `validate`/`ingest`.

### Kolejka i ranking

Przykład ex0 pokazuje `Numeric value 0: 1`, `Numeric value 1: 2` itd.
Ex2 pokazuje `"item_3"`, `"item_4"` po wcześniejszych outputach — to dowód,
że **rank rośnie globalnie per procesor przy ingekcji**, a nie jest pozycją
w aktualnej kolejce.

Prosty model:

```python
class DataProcessor(ABC):
    def __init__(self) -> None:
        self._items: list[tuple[int, str]] = []
        self._next_rank = 0
        self._total = 0

    @abstractmethod
    def validate(self, data: Any) -> bool: ...

    @abstractmethod
    def ingest(self, data: Any) -> None: ...

    def _store(self, value: str) -> None:
        self._items.append((self._next_rank, value))
        self._next_rank += 1
        self._total += 1

    def output(self) -> tuple[int, str]:
        if not self._items:
            raise IndexError("No data to output")
        return self._items.pop(0)

    @property
    def remaining(self) -> int:
        return len(self._items)

    @property
    def total(self) -> int:
        return self._total
```

`output` jest FIFO: najstarszy element wychodzi pierwszy. `pop(0)` na małej
liście jest w porządku; `deque` nie jest potrzebny i nie jest w temacie.

### NumericProcessor

```python
class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, bool):
            return False
        if isinstance(data, (int, float)):
            return True
        return (
            isinstance(data, list)
            and len(data) > 0
            and all(
                isinstance(item, (int, float))
                and not isinstance(item, bool)
                for item in data
            )
        )

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")
        values = data if isinstance(data, list) else [data]
        for value in values:
            self._store(str(value))
```

Dlaczego `bool` osobno: `bool` jest podklasą `int`, a `True`/`False` nie
są tym, co PDF nazywa danymi numerycznymi. Jeśli recenzent zapyta, powiedz,
że to świadoma decyzja; jeśli wolisz je akceptować, uzasadnij.

**Pułapka `all([])`:** `all([])` zwraca `True`, bo nie ma żadnego elementu,
który mógłby być fałszywy (vacuous truth). Bez `len(data) > 0` pusta lista
przeszłaby `validate`, a `ingest` nie zapisałby nic — procesor „połknąłby”
pustą listę, mimo że nie ma danych do przetworzenia. Warunek `len(data) > 0`
odrzuca ten przypadek. PDF nie testuje pustej listy, więc to **opcjonalne
zabezpieczenie**: jeśli świadomie chcesz akceptować pustą listę, powiedz to
na obronie i pokaż, jaki ma to wpływ na `total`/`remaining`; nie zostawiaj
tego przypadkiem.

Sygnatura `ingest` jest węższa niż `Any` w bazie — PDF wprost tego chce
(„signature must reflect accepted types”). Przy `Any` w bazie `mypy` zwykle
to akceptuje; jeśli zgłosi override, wyjaśnij lub użyj precyzyjnego
`# type: ignore[override]` z uzasadnieniem.

### TextProcessor

`validate`: `str` albo `list[str]`; PDF nie mówi „niepusta”. Jeśli używasz
`all(...)`, pamiętaj, że `[]` przejdzie (`all([])` to `True`). Dodanie
`len(data) > 0` to świadome zaostrzenie, nie twardy wymóg PDF-a — jeśli je
wprowadzasz, uzasadnij na obronie. `ingest`: `str | list[str]`; każdy
element zapisz osobno przez `_store`. String `"42"` jest stringiem, więc
`TextProcessor` go zaakceptuje, a `NumericProcessor` nie.

**Apostrofy w logu nie oznaczają typu.** W przykładzie PDF-a
`Trying to validate input '42': False` apostrofy pochodzą ze wzorca
`f"Trying to validate input '{val}': ..."` — ten sam wzorzec otacza
`42` w `NumericProcessor` i `Hello` w `TextProcessor`. Testowaną wartością
jest więc liczba `42` (`int`), a nie string `"42"`; `TextProcessor`
słusznie zwraca `False`. Gdyby naprawdę przekazać string `"42"`, wymaganie
„ingests str and lists of strings” mówi `True`. To nie jest sprzeczność
w PDF-ie i nie dodawaj filtra „string wyglądający jak liczba jest zły”.

### LogProcessor

`validate`: `dict[str, str]` albo lista takich dictów; wszystkie klucze
i wartości stringami. PDF nie wymaga niepustości, ale `all([])` i pusty
`{}` przechodzą walidację „wszystkie elementy są stringami”. Jeśli chcesz
je odrzucać, dodaj `len(...) > 0` i nazwij to zabezpieczeniem, nie
wymogiem. `ingest`: `dict[str, str] | list[dict[str, str]]`. Format wpisu
dopasuj do przykładu:

```text
NOTICE: Connection to server
ERROR: Unauthorized access!!
```

Najprościej: `": ".join(entry.values())` — dict zachowuje kolejność
wstawiania. Jeśli chcesz być bardziej precyzyjny, użyj znanych kluczy
`log_level` i `log_message`; ale wtedy kod zależy od konkretnego kształtu
dicta. Wybierz jedno i uzasadnij.

### Test w `__main__`

Musisz pokazać:

- `validate` na poprawnych i błędnych danych;
- `ingest` bez walidacji na złych danych → wyjątek;
- przetworzenie danych i `output` (Numeric 3, Text 1, Log 2).

To wywołanie złego typu:

```python
try:
    numeric.ingest("foo")
except ValueError as e:
    print(f"Got exception: {e}")
```

`mypy` zgłosi błąd, bo `"foo"` nie pasuje do sygnatury `ingest`. To jest
**celowe**. Jeśli chcesz czysty `mypy`, dodaj `# type: ignore[arg-type]`
i wyjaśnij, że to test błędnej ścieżki; PDF dopuszcza warning.

### Pułapki ex0

- `DataProcessor` jest ABC — nie można `DataProcessor()`.
- `output()` na pustej kolejce: ustal zachowanie i nie crashuj w testach z PDF.
- Rank ma rosnąć przy ingekcji, nie przy output.
- `validate` musi zwracać `bool`, nie string.
- `ingest` ma rzucać wyjątek przy złych danych, nie po cichu ignorować.
- `NumericProcessor` przyjmuje listy mieszane (`[1, 2.5]`).
- Uważaj na `all([])`: pusta lista jest „wszędzie poprawna”; dodaj
  `len(data) > 0`, jeśli chcesz ją odrzucić.
- Text i Log przechowują każdy element osobno, nie sklejone.

---

## 5. Ex1 — Data Stream

### Co dodajesz

Klasę `DataStream` z metodami:

```python
def register_processor(self, proc: DataProcessor) -> None: ...
def process_stream(self, stream: list[Any]) -> None: ...
def print_processors_stats(self) -> None: ...
```

Skopiuj cały ex0 do `data_stream.py`, a potem dopisz `DataStream`. Nie
importuj `data_processor.py`; ex0–ex2 mają być samodzielne.

### Routing

Dla każdego elementu:

1. przejdź po zarejestrowanych procesorach;
2. pierwszy, którego `validate(element)` zwraca `True`, dostaje `ingest`;
3. jeśli żaden nie pasuje, wypisz:

```text
DataStream error - Can't process element in stream: <element>
```

Użyj `str(element)`, żeby lista/dict wyglądały jak w przykładzie. Przerwij
pętlę po pierwszym dopasowaniu — element ma trafić tylko do jednego
procesora.

### Statystyki

`print_processors_stats`:

- brak procesorów → `No processor found, no data`;
- dla każdego procesora:

```text
Numeric Processor: total 4 items processed, remaining 4 on processor
```

Nazwę można wyprowadzić z `type(proc).__name__`; np.
`NumericProcessor` → `Numeric Processor`. `total` to liczba przyjętych
elementów, `remaining` to długość kolejki. Te wartości trzymaj w
`DataProcessor` (properties), nie licz ich po stronie `DataStream` z
konkretnych klas.

### Wyjątki

`validate` ma chronić przed złym `ingest`, ale jeśli `ingest` mimo to
rzuci wyjątek, `DataStream` nie powinien wywalić całego strumienia. Złap
swój wyjątek (np. `ValueError`) i wypisz błąd; przejdź do kolejnego
elementu. Nie łap `BaseException`/`KeyboardInterrupt`.

### Test

Odtwórz scenariusz z PDF-a:

1. zainicjalizuj stream i pokaż statystyki (brak procesorów);
2. zarejestruj `NumericProcessor`;
3. wyślij pierwszą partię (część elementów nie ma procesora);
4. pokaż statystyki;
5. zarejestruj Text i Log;
6. wyślij tę samą partię;
7. pokaż statystyki;
8. skonsumuj 3/2/1 elementy przez `output`;
9. pokaż statystyki.

Output z PDF-a jest kontraktem; nie zmieniaj nazw „Numeric Processor” itd.

### Pułapki ex1

- `DataStream` nie może sprawdzać `isinstance(proc, NumericProcessor)`;
  ma używać tylko `DataProcessor`.
- Statystyki muszą być per procesor, nie globalne.
- Element, który nie pasuje, nie może zniknąć bez komunikatu.
- `remaining` maleje po `output`; `total` nie maleje.
- Nie duplikuj danych: jeden element trafia do jednego procesora.

---

## 6. Ex2 — Data Pipeline

### Co dodajesz

- `ExportPlugin(Protocol)`:

```python
class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None: ...
```

- `DataStream.output_pipeline(self, nb: int, plugin: ExportPlugin) -> None`.
- Co najmniej `CSVPlugin` i `JSONPlugin`.

Skopiuj ex1 do `data_pipeline.py` i rozwijaj.

### `output_pipeline`

Dla każdego zarejestrowanego procesora:

1. pobierz do `nb` elementów przez `output()`;
2. jeśli lista jest niepusta, wywołaj `plugin.process_output(batch)`.

`output()` już usuwa elementy, więc statystyki `remaining` maleją. Nie
wywołuj `output()` na pustym procesorze bez sprawdzenia — zdefiniuj
`has_data()`/`remaining` i przerwij.

Kolejność: jeden plugin call na procesor, nie na element. `data` to lista
`(rank, value)` z jednego procesora.

### CSVPlugin

Bez importu `csv`:

```python
class CSVPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("CSV Output:")
        print(",".join(value for _, value in data))
```

Dla logów wartości są już `"LEVEL: message"`; dla numeric/text to zwykłe
stringi. Jeśli wartość zawiera przecinek, „valid CSV” wymagałby cudzysłowów;
w danych z PDF-a ich nie ma.

### JSONPlugin

Bez importu `json`, dokładnie w formacie z PDF-a — nagłówek
`JSON Output:` i **jedna** linia JSON:

```python
class JSONPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("JSON Output:")
        body = ", ".join(
            f'"item_{rank}": "{value}"' for rank, value in data
        )
        print("{" + body + "}")
```

Przykład z PDF-a:

```text
JSON Output:
{"item_3": "42", "item_4": "21", "item_5": "32"}
```

Klucz to rank z `output()`, nie indeks w bieżącej liście. Wartość zawsze
string. Jeśli dane mogą zawierać cudzysłowy/backslashe, trzeba je escapować
przed wstawieniem; w przykładzie z PDF-a ich nie ma. Nie drukuj `{`,
zawartości i `}` w trzech liniach — to nie jest ten format.

### Protocol vs ABC

`ExportPlugin` to `Protocol`, więc `CSVPlugin`/`JSONPlugin` **nie muszą**
dziedziczyć. `DataStream` przyjmuje cokolwiek, co ma `process_output` o
właściwym kształcie. To jest duck typing sprawdzany statycznie przez
`mypy`, a nie przez `isinstance`.

Jeśli chcesz runtime check, potrzebujesz `@runtime_checkable`; PDF tego nie
wymaga. Nie dodawaj `isinstance(plugin, ExportPlugin)` bez potrzeby.

### Test

Odtwórz output z PDF-a:

- pierwsza partia: CSV, trzy bloki `CSV Output:`;
- statystyki po zużyciu;
- druga partia: JSON, trzy bloki `JSON Output:`;
- statystyki po zużyciu.

### Pułapki ex2

- Nie importuj `json`/`csv`; buduj stringi ręcznie.
- `process_output` dostaje listę tuple, nie pojedynczy tuple.
- Nie zużywaj `nb` globalnie; to limit per procesor.
- JSON ma nagłówek `JSON Output:` i jedną linię `{"item_...": "..."}`;
  nie trzy linie i nie brak nagłówka.
- Rank w JSON to `rank`, nie kolejny indeks 0..n.
- Puste procesory nie powinny produkować pustych outputów bez potrzeby.
- Protocol nie daje automatycznego `isinstance`; to tylko typing.

---

## 7. Ex3 — Entity Factories and Capabilities

### Pakiet ex3

Sugerowany podział:

```text
ex3/
|-- __init__.py
|-- creatures.py       # Creature + concrete entities
|-- capabilities.py    # TransformCapability
`-- factories.py       # CreatureFactory + concrete factories
```

`ex3/__init__.py` ma wystawiać **fabryki** i abstrakcyjne typy potrzebne
do typowania, ale **nie konkretne encje**:

```python
from .capabilities import TransformCapability
from .creatures import Creature
from .factories import (
    CreatureFactory,
    FlameFactory,
    TransformCreatureFactory,
)

__all__ = [
    "Creature",
    "TransformCapability",
    "CreatureFactory",
    "FlameFactory",
    "TransformCreatureFactory",
]
```

Jeśli recenzent czyta „only expose the factories” bardzo dosłownie, możesz
nie eksportować `Creature`/`TransformCapability` z `__init__`, a importować
je w `battle.py`/`capacitor.py` z podmodułów. Ważne: `ex3.Flameling` ma
**nie** istnieć.

### Creature

```python
class Creature(ABC):
    def __init__(self, name: str, creature_type: str) -> None:
        self.name = name
        self.creature_type = creature_type

    @abstractmethod
    def attack(self) -> str: ...

    def describe(self) -> str:
        return f"{self.name} is a {self.creature_type} type Creature"
```

`describe` jest konkretne; `attack` abstrakcyjne. `Flameling` i `Pyrodon`
dziedziczą i zwracają swoje komunikaty:

```text
Flameling uses Ember!
Pyrodon uses Flamethrower!
```

Typy: `Fire`, `Fire/Flying`.

### TransformCapability

```python
class TransformCapability(ABC):
    def __init__(self) -> None:
        self._transformed = False

    @abstractmethod
    def transform(self) -> str: ...

    @abstractmethod
    def revert(self) -> str: ...
```

Nie dziedziczy po `Creature`. `Shiftling` i `Morphagon` dziedziczą po
obu:

```python
class Shiftling(Creature, TransformCapability):
    def __init__(self) -> None:
        Creature.__init__(self, "Shiftling", "Normal")
        TransformCapability.__init__(self)
```

`attack` sprawdza `_transformed`:

- normalnie `"Shiftling attacks normally."`;
- po transformacji `"Shiftling performs a boosted strike!"`.

`transform`/`revert` zwracają komunikaty z PDF-a. `Morphagon` ma własne
komunikaty (`"morphs into a dragonic battle form!"`, `"unleashes a
devastating morph strike!"`, `"stabilizes its form."`).

Dlaczego `TransformCapability` nie jest `Creature`: nie każda encja ma tę
zdolność. Gdyby `transform`/`revert` były w `Creature`, każda encja
musiałaby je implementować, a `NormalStrategy`/fabryki musiałyby się
liczyć z metodami, których nie potrzebują. To łamie zasadę „ability should
not be forced onto every entity”.

### Fabryki

```python
class CreatureFactory(ABC):
    @abstractmethod
    def create_base(self) -> Creature: ...

    @abstractmethod
    def create_evolved(self) -> Creature: ...
```

`FlameFactory` zwraca `Flameling`/`Pyrodon`; `TransformCreatureFactory` —
`Shiftling`/`Morphagon`. Klient nie wie, jakie klasy dostanie.

### `battle.py`

Funkcje:

1. `test_factory(factory: CreatureFactory) -> None`: tworzy base/evolved,
   wypisuje `describe()` i `attack()`.
2. `fight(f1: CreatureFactory, f2: CreatureFactory) -> None`: bierze base
   z obu, wypisuje `describe`, `vs.`, `fight!`, potem ataki.

Output z PDF-a jest wzorem. Nie importuj konkretnych encji; używaj
fabryk i `Creature`.

### `capacitor.py`

Bierze `TransformCreatureFactory`, tworzy base/evolved, a dla każdej:

1. `describe()`;
2. `attack()`;
3. `transform()`;
4. `attack()` (stan zmieniony);
5. `revert()`.

Ponieważ fabryka zwraca `Creature`, do wywołania `transform` użyj
`isinstance(creature, TransformCapability)` i obsłuż `False` (np.
`raise TypeError`). To jest bezpieczne zawężenie typu; nie sprawdzaj
konkretnej klasy.

### Pułapki ex3

- `TransformCapability` nie może dziedziczyć po `Creature`.
- `Shiftling`/`Morphagon` muszą jawnie zainicjalizować obie bazy; MRO z
  `ABC` bywa mylące.
- `ex3/__init__.py` nie może importować `Flameling`/`Pyrodon` itd.
- `battle.py` ma używać fabryk, nie `Flameling(...)` bezpośrednio.
- `isinstance` służy do capability, nie do rozpoznawania rodziny.
- `attack` po `transform` musi zwracać inny komunikat; stan ma być trwały
  do `revert`.

---

## 8. Ex4 — Abstract Strategy

### Pakiet ex4

Sugerowany podział:

```text
ex4/
|-- __init__.py
`-- strategies.py
```

`ex4/__init__.py` wystawia `BattleStrategy`, `NormalStrategy`,
`AggressiveStrategy` i wyjątek `InvalidStrategyError`.

### `BattleStrategy`

```python
class BattleStrategy(ABC):
    @abstractmethod
    def act(self, entity: Creature) -> None: ...

    @abstractmethod
    def is_valid(self, entity: Creature) -> bool: ...
```

`NormalStrategy`:

- `is_valid` → `True` dla każdej encji;
- `act` → `print(entity.attack())`.

`AggressiveStrategy`:

- `is_valid` → `isinstance(entity, TransformCapability)`;
- `act` → jeśli invalid, rzuć `InvalidStrategyError` z komunikatem;
  jeśli valid: `print(entity.transform())`, `print(entity.attack())`,
  `print(entity.revert())`.
- **Pułapka `mypy` w `act`:** `mypy` nie zawęża typu `entity: Creature` do
  `TransformCapability` przez samo `if not self.is_valid(entity):` (bo nie
  wnioskuje zawężenia z wywołania metody pomocniczej). Jeśli napiszesz:

  ```python
  if (not self.is_valid(entity)
          or not isinstance(entity, TransformCapability)):
      raise InvalidStrategyError(...)
  ```

  zachowasz wywołanie `is_valid()` i jednocześnie dasz `mypy --strict`
  dowód, że `entity.transform()` i `entity.revert()` istnieją.

Komunikat błędu z PDF-a:

```text
Invalid Creature 'Flameling' for this aggressive strategy
```

Wyjątek ma jasno mówić, co jest nie tak; turniej go łapie i wypisuje
`Battle error, aborting tournament: ...`.

### `tournament.py`

Importuje:

- fabryki z `ex3`;
- strategie i wyjątek z `ex4`;
- `Creature`/`CreatureFactory` do typów.

Funkcja `battle(opponents: list[tuple[CreatureFactory,
BattleStrategy]]) -> None`:

1. wypisz `*** Tournament ***` i liczbę przeciwników;
2. dla każdej pary (każdy z każdym razem, bez powtórzeń):
   - stwórz base z obu fabryk;
   - wypisz `describe`, `vs.`, `now fight!`;
   - zastosuj strategię pierwszego, potem drugiego;
   - jeśli któraś para jest niepoprawna, złap wyjątek, wypisz
     `Battle error, aborting tournament: ...` i **przerwij turniej**.
3. Nie sprawdzaj konkretnej rodziny; decyzja należy do strategii.

Bez `itertools` (niedozwolone): użyj podwójnej pętli po indeksach i
`opponents[i]`, `opponents[j]` dla `j > i`.

### Przykład działania

Turniej 0: `(Flameling+Normal)`, `(Shiftling+Aggressive)` — działa;
Flameling atakuje normalnie, Shiftling transformuje/atakuje/wraca.

Turniej 1: `(Shiftling+Aggressive)`, `(Flameling+Aggressive)` — Shiftling
działa, potem Flameling jest niepoprawny dla Aggressive; wyjątek i abort.

### Pułapki ex4

- `AggressiveStrategy` nie może sprawdzać `Flameling`/`Shiftling`;
  tylko `TransformCapability`.
- Kolejność jest subtelna: `act` ma **na początku** sprawdzić
  `if not self.is_valid(entity): raise InvalidStrategyError(...)`. Turniej
  nie może jednak sprawdzić obu encji „z góry”, przed pierwszym `act`:
  w `Tournament 1 (error)` z PDF-a Shiftling najpierw normalnie
  transformuje/atakuje/wraca, a dopiero potem Flameling wywala błąd.
  Gdyby turniej prewalidował całą parę, zniknęłyby trzy linie Shiftlinga
  i output nie zgadzałby się z PDF-em. Jeśli turniej używa `is_valid`,
  to per encja, bezpośrednio przed jej `act`.
- Turniej ma przerwać po pierwszym błędzie, nie kontynuować.
- `ex4` importuje `Creature`/`TransformCapability` z ex3; nie duplikuj
  hierarchii.
- `NormalStrategy` ma działać dla każdej encji, także transformującej.
- Nowa strategia nie powinna wymagać zmian w turnieju.

---

## 9. Kolejność pracy

1. **Ex0:** klasy ABC + kolejka + testy; dopiero potem ex1.
2. **Ex1:** skopiuj ex0, dodaj `DataStream` i statystyki.
3. **Ex2:** skopiuj ex1, dodaj Protocol + pluginy + `output_pipeline`.
4. **Ex3:** pakiet `ex3`, encje, capability, fabryki, `battle.py`,
   `capacitor.py`.
5. **Ex4:** pakiet `ex4`, strategie, `tournament.py`.
6. **Testy:** każdy plik osobno, potem `flake8`/`mypy`.

Nie zaczynaj ex4 przed ex3: strategia potrzebuje `Creature` i
`TransformCapability`.

---

## 10. Testy

```bash
cd "Python Modules/P06bis"

python3 data_processor.py
python3 data_stream.py
python3 data_pipeline.py
python3 battle.py
python3 capacitor.py
python3 tournament.py

flake8 --max-line-length=79 --exclude=.venv \
  data_processor.py data_stream.py data_pipeline.py \
  battle.py capacitor.py tournament.py ex3 ex4
mypy --exclude '(^|/)\.venv/' \
  data_processor.py data_stream.py data_pipeline.py \
  battle.py capacitor.py tournament.py ex3 ex4
mypy --strict --exclude '(^|/)\.venv/' \
  data_processor.py data_stream.py data_pipeline.py \
  battle.py capacitor.py tournament.py ex3 ex4
```

Jawne ścieżki są najbezpieczniejsze: `flake8 .`/`mypy .` wciągnęłyby
`.venv/`, jeśli ktoś je tu stworzy. Jeśli wolisz kropkę, dodaj
`--exclude=.venv` (flake8) albo `--exclude '(^|/)\.venv/'` (mypy).

Oczekiwane:

- ex0: `Testing Numeric Processor...`, `Got exception: Improper numeric
  data`, `Numeric value 0: 1` itd.
- ex1: `No processor found, no data`, komunikaty `DataStream error`, stats.
- ex2: `CSV Output:` i `JSON Output:` z właściwymi rankami.
- ex3: `Testing factory`, `Testing battle`, `Testing Creature with transform
  capability`.
- ex4: `Tournament 0 (basic)` działa; `Tournament 1 (error)` kończy się
  `Battle error, aborting tournament: ...`.

`mypy` w ex0 może zgłosić celowy błąd przy `ingest("foo")`; to opisany
warning. Reszta ma być czysta.

---

## 11. Pytania na obronę

| Pytanie | Odpowiedź |
|---|---|
| Po co ABC? | Wymusza implementację `validate`/`ingest`; nie można utworzyć obiektu bez kontraktu. |
| Co się stanie z `DataProcessor()`? | `TypeError`: klasa abstrakcyjna ma niezaimplementowane metody. |
| ABC vs Protocol? | ABC wymaga dziedziczenia i jawnych metod; Protocol to typing strukturalny — wystarczy kształt, bez dziedziczenia. |
| Po co `validate` przed `ingest`? | `validate` mówi, czy dane pasują; `ingest` zakłada poprawność i może rzucić, jeśli ktoś pominie walidację. |
| Dlaczego `ingest` ma węższą sygnaturę? | Bo konkretny procesor wie, co przyjmuje; PDF wprost tego wymaga. |
| Co robi `output`? | Zwraca `(rank, value)` najstarszego elementu i usuwa go (FIFO). |
| Skąd rank? | Rośnie przy ingekcji, per procesor; nie jest pozycją w kolejce. |
| Dlaczego `DataStream` nie zna typów? | Bo używa `DataProcessor` i polimorfizmu; nowy procesor nie wymaga zmian w streamie. |
| Co się dzieje z nieznanym elementem? | Komunikat `DataStream error - Can't process element...`, stream leci dalej. |
| Co daje Protocol w ex2? | Plugin nie musi dziedziczyć; wystarczy `process_output`; łatwo dodać nowy format. |
| Dlaczego JSON ręcznie? | `json` nie jest na liście importów; PDF mówi „manually create valid JSON strings”. |
| Co robi abstract factory? | Klient dostaje fabrykę i tworzy base/evolved, nie znając konkretnych klas. |
| Dlaczego capability nie dziedziczy po Creature? | Nie każda encja ma transform; zdolność nie może być wymuszona na całej hierarchii. |
| Jak strategy sprawdza zdolność? | `isinstance(entity, TransformCapability)`, nie konkretna klasa. |
| Co się dzieje przy niepoprawnej parze? | `InvalidStrategyError`, turniej łapie, wypisuje błąd i przerywa. |
| Gdzie przenosi się decyzja o zachowaniu? | Do strategii; turniej nie zna rodzin ani capability. |
| Jak dodać nowy typ danych? | Nowy `DataProcessor` + rejestracja; `DataStream` bez zmian. |
| Jak dodać nową rodzinę encji? | Nowe konkretne klasy + fabryka; klient/strategia bez zmian. |
| Jak dodać nową strategię? | Nowa klasa `BattleStrategy`; turniej dostaje ją w tuple. |
| Po co type hints? | Kontrakt i `mypy`; np. `list[tuple[int,str]]` w pluginie. |

### Live taski

1. Dodaj `BoolProcessor` (lub `DictProcessor`) i zarejestruj go.
2. Dodaj plugin `XMLPlugin` z `process_output` i użyj go w pipeline.
3. Dodaj nową encję `Aqualing` + fabrykę; nie zmieniaj turnieju.
4. Dodaj nową strategię `DefensiveStrategy`; pokaż, że turniej jej nie zna,
   ale działa.
5. Spraw, by `AggressiveStrategy` odrzucała encję bez capability.
6. Dodaj nową capability i nowy typ ataku; pokaż, gdzie trzeba zmienić
   kod, a gdzie nie.

---

## 12. Checklista końcowa

- [ ] drzewo plików dokładnie jak w PDF;
- [ ] ex0–ex2 samodzielne, każdy uruchamia się osobno;
- [ ] `DataProcessor` ABC, `output` FIFO z rankiem;
- [ ] `DataStream` routuje i nie wywala się na złym elemencie;
- [ ] `ExportPlugin` Protocol; CSV/JSON bez importów;
- [ ] `ex3` ma `__init__.py` i wystawia fabryki, nie konkretne encje;
- [ ] `TransformCapability` nie dziedziczy po `Creature`;
- [ ] `battle.py` i `capacitor.py` używają fabryk/capability;
- [ ] `ex4` ma `__init__.py`, strategie i wyjątek;
- [ ] `tournament.py` nie sprawdza konkretnych rodzin;
- [ ] `flake8`, `mypy`, `mypy --strict` — czyste lub tylko celowy warning
      z ex0;
- [ ] umiesz wyjaśnić ABC vs Protocol, fabrykę, capability i strategy.

---

## 13. Pytania z niebieskich ramek PDF-a

### 1. „How does polymorphism allow the DataStream to handle different data types in the stream without knowing their specific implementations? What are the benefits of this design approach?”

**Odpowiedź:** `DataStream` trzyma `list[DataProcessor]` i dla każdego
elementu woła `validate`, a potem `ingest` na pierwszym procesorze, który
zwrócił `True`. Nie sprawdza `isinstance(proc, NumericProcessor)` ani
konkretnej klasy. Korzyści: nowy procesor nie wymaga zmian w `DataStream`,
kod jest otwarty na rozszerzenia, testy są prostsze, a logika obsługi danych
jest w procesorach, nie w strumieniu.

### 2. „DataProcessor is an ABC and ExportPlugin is a Protocol. Both constrain what a class must provide. What is the actual difference, and why does a plugin system want the second one?”

**Odpowiedź:** ABC to dziedziczenie **nominalne**: klasa musi dziedziczyć po
`DataProcessor` i zaimplementować metody abstrakcyjne; ABC blokuje
instancjonowanie. `Protocol` to typing **strukturalny**: wystarczy, że klasa
ma metodę `process_output` o właściwym kształcie; nie musi dziedziczyć.
Plugin system chce `Protocol`, bo zewnętrzny plugin może być niezależny od
twego pakietu i nie musi importować `ExportPlugin`. To jest duck typing
sprawdzany statycznie przez `mypy`; runtime check nie jest wymagany
(`@runtime_checkable` trzeba by dodać świadomie).

### 3. „A capability is an abstract class deliberately not a Creature. What would break, or become impossible, if you had put transform and revert on the Creature base class instead?”

**Odpowiedź:** gdyby `transform`/`revert` były w `Creature`, **każda**
encja musiałaby je implementować, także `Flameling`/`Pyrodon`, które nie mają
tej zdolności. Strategie i fabryki musiałyby się liczyć z metodami, których
dana encja nie potrzebuje; nie dałoby się odróżnić encji transformującej od
zwykłej przez `isinstance` i capability. `TransformCapability` jako osobna
klasa pozwala dziedziczyć ją tylko tym encjom, które naprawdę transformują.

### 4. „The tournament code never checks which family an entity belongs to, yet each one fights differently. Where did that decision move to, and what does that buy you the day a new capability is added?”

**Odpowiedź:** decyzja przeniosła się do `BattleStrategy` (`NormalStrategy`
vs `AggressiveStrategy`), wybieranej per przeciwnik. Turniej zna tylko
`CreatureFactory` i `BattleStrategy`, woła `act`; nie zna rodzin. Dodanie
nowej capability/strategii nie wymaga zmian w turnieju — wystarczy nowa
klasa strategii i przekazanie jej w tuple; turniej dalej działa przez
polimorfizm.

---

## 14. Dodatkowe pytania i ewaluacja

- **Dlaczego `DataProcessor()` rzuca `TypeError`?** Bo ma abstrakcyjne
  `validate`/`ingest`; nie można utworzyć obiektu bez implementacji.
- **Dlaczego `output` jest FIFO?** `pop(0)` wyjmuje najstarszy element;
  rank był nadany przy ingekcji, nie przy output.
- **Co się dzieje z elementem, którego żaden procesor nie akceptuje?**
  `DataStream` wypisuje `DataStream error - Can't process element...`
  i idzie dalej.
- **Dlaczego JSON jest budowany ręcznie?** `json` nie jest na liście
  dozwolonych importów; PDF wymaga manualnego stringa i formatu
  `{"item_rank": "value"}` w jednej linii.
- **Dlaczego `AggressiveStrategy.act` ma sprawdzać `is_valid` i
  `isinstance`?** `act` ma rzucić wyjątek dla niepoprawnej encji, a
  `isinstance` zawęża typ dla `mypy --strict`.
- **Dlaczego turniej nie prewaliduje całej pary?** Bo w `Tournament 1`
  Shiftling ma najpierw wykonać swoje akcje, a dopiero potem Flameling
  wywala błąd; prewalidacja pary usunęłaby output Shiftlinga.
- **Co pokazać na żywo?** Nowy `DataProcessor` i rejestrację, nowy plugin,
  nową encję/fabrykę, nową strategię bez zmian w turnieju; patrz live taski
  w sekcji 11.
