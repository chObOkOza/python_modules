# P06bis — Code Nexus: notatki obronne

Ten plik dotyczy **kodu z `~/Documents/42Warsaw/M2/PythonEnd/P06bis`** — tej
wersji, która jest w repo na `vogsphere`. W `Python_Modules/P06bis` jest
stary, zepsuty szkielet (puste pliki i `SyntaxError` w `data_processor.py`);
nie używaj tamtego katalogu do obrony.

Jak czytać:

1. Przeczytaj sekcję, zamknij plik i powiedz ją **na głos** swoimi słowami.
2. Nie recytuj definicji. Wskaż plik/linię, powiedz co się dzieje, a potem
   nazwij mechanizm.
3. Odpowiadaj schematem:

   > **kontrakt → mechanizm → skutek → co by było, gdyby inaczej**

4. Pytania z niebieskich ramek PDF-a są w sekcji 8. To je musisz umieć
   odpowiedzieć bez zaglądania.
5. Na końcu jest lista „ostatnie 10 minut” i szybka ściąga.

### Plan czytania

- **20 minut:** sekcje 1 (karta 60 s), 8 (niebieskie ramki), 14
  (ostatnie 10 minut), 15 (szybka ściąga).
- **60 minut:** sekcje 1, 3, 4, 5, 8, 14, 15.
- **Pełne przygotowanie:** sekcje 1–15, z naciskiem na 9 (rozszerzone
  Q&A) i 10 (zadania na żywo).

---

## 1. Karta 60 sekund

**Code Nexus** to projekt o architekturze abstrakcyjnej. Ma dwie części.

**Część danych (ex0–ex2):**

- `data_processor.py` — hierarchia `DataProcessor` (ABC) i trzy procesory:
  `NumericProcessor`, `TextProcessor`, `LogProcessor`. Każdy ma `validate`,
  `ingest` i wspólne `output`. `output` zwraca najstarszy element kolejki
  jako `(rank, value)` i go usuwa.
- `data_stream.py` — `DataStream` trzyma `list[DataProcessor]`. Dla każdego
  elementu strumienia pyta po kolei procesory `validate`; pierwszy, który
  powie `True`, dostaje `ingest`. Stream nie wie, jakie to konkretnie klasy.
- `data_pipeline.py` — dochodzi `ExportPlugin` jako `Protocol` i pluginy
  `CSVPlugin`/`JSONPlugin`; `output_pipeline(nb, plugin)` pobiera do `nb`
  elementów z każdego procesora i przekazuje je pluginowi.

**Część walki (ex3–ex4):**

- `ex3/` — pakiet z fabrykami i zdolnościami. `Creature` (ABC) ma
  `describe()` i abstrakcyjne `attack()`. `TransformCapability` (ABC) **nie
  dziedziczy** po `Creature`; to osobna zdolność. `Shiftling` i `Morphagon`
  dziedziczą po obu. `CreatureFactory` (ABC) tworzy `base`/`evolved`;
  `FlameFactory` i `TransformCreatureFactory` zwracają konkrety.
- `ex4/` — `BattleStrategy` (ABC), `NormalStrategy`, `AggressiveStrategy`,
  `InvalidStrategyError`. Turniej dostaje pary `(factory, strategy)` i
  każe strategiom walczyć; sam nie zna konkretnych rodzin.

**Jedno zdanie do zapamiętania:**

> `DataStream` i turniej zależą od interfejsów (`DataProcessor`,
> `BattleStrategy`), a nie od konkretnych klas. Nowe zachowanie dodajesz
> nowym obiektem, a nie nowym `if` w istniejącym kodzie.

### Drzewo

```text
P06bis/
├── data_processor.py      # ex0: ABC + 3 procesory + demo
├── data_stream.py         # ex1: DataStream + demo
├── data_pipeline.py       # ex2: Protocol + CSV/JSON + output_pipeline
├── battle.py              # test ex3: fabryki
├── capacitor.py           # test ex3: transform capability
├── tournament.py          # test ex4: strategie
├── ex3/
│   ├── __init__.py        # eksportuje TYLKO fabryki
│   ├── creatures.py       # Creature, Flameling, Pyrodon
│   ├── capabilities.py    # TransformCapability, Shiftling, Morphagon
│   └── factories.py       # CreatureFactory, FlameFactory,
│                          # TransformCreatureFactory
└── ex4/
    ├── __init__.py        # eksportuje strategie i wyjątek
    └── strategies.py      # BattleStrategy, Normal/Aggressive
```

`ex0`–`ex2` są samodzielne: każdy plik ma własną kopię hierarchii i można
go uruchomić osobno. `ex3` i `ex4` to pakiety i importują się nawzajem
(`ex4` importuje typy z `ex3`).

---

## 2. Jak tłumaczyć kod komuś, kto nie zna projektu

Najprostsze analogie:

| Element | Analogia |
|---|---|
| `DataProcessor` | urzędnik z własną skrzynką na dokumenty |
| `validate` | urzędnik pyta: „czy ten dokument należy do mojej skrzynki?” |
| `ingest` | urzędnik przyjmuje dokument i nadaje mu numer biletu |
| `output` | wydanie najstarszego dokumentu z jego numerem biletu |
| `DataStream` | dyspozytor, który dla każdego dokumentu pyta kolejnych urzędników |
| `ExportPlugin` | ogłoszenie o pracę: „kto potrafi `process_output`?” |
| `TransformCapability` | certyfikat umiejętności, np. „umiem się przemieniać” |
| `CreatureFactory` | dostawca, który na życzenie daje „podstawową” lub „ewoluowaną” wersję |
| `BattleStrategy` | taktyka/playbook, który mówi, jak walczyć |
| `tournament` | sędzia, który dobiera pary i każe strategiom działać |

To są tylko analogie. Na obronie od razu dodaj język techniczny:
„to jest polimorfizm”, „to jest abstrakcyjna fabryka”, „to jest
`Protocol`”, „to jest zdolność jako mixin”.

---

## 3. Strona danych — `data_processor.py` (ex0)

### 3.1 Klasa bazowa

`DataProcessor(ABC)` ([data_processor.py:5](../PythonEnd/P06bis/data_processor.py#L5)):

```python
class DataProcessor(ABC):
    def __init__(self, name: str) -> None:
        self.name: str = name
        self._storage: list[tuple[int, str]] = []
        self._counter: int = 0

    def _store(self, value: str) -> None:
        self._storage.append((self._counter, value))
        self._counter += 1

    @property
    def total(self) -> int:
        return self._counter

    @property
    def remaining(self) -> int:
        return len(self._storage)

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if not self._storage:
            raise IndexError(f"No data available in {self.name}")
        return self._storage.pop(0)
```

Co tu się dzieje:

- `_storage` to lista par `(rank, value)`. `rank` jest **nadawany przy
  `ingest`**, rośnie globalnie dla danego procesora.
- `_counter` to licznik przyjętych elementów; `total` go zwraca i nigdy nie
  maleje. `remaining` to długość kolejki; maleje po `output`.
- `output` jest FIFO: `pop(0)` wyjmuje **najstarszy** element. Zwraca
  parę `(rank, value)` i usuwa ją.
- `name` nie jest wymagane przez PDF, ale jest wygodne do statystyk.
- `validate` i `ingest` są abstrakcyjne: klasa bazowa mówi, *co* ma być
  zrobione, a konkretne procesory mówią, *jak*.

### 3.2 Kluczowa odpowiedź: dlaczego `rank` nie jest pozycją w kolejce?

Bo numer jest nadawany **w momencie przyjęcia**, a nie wydania. Jeśli
przyjmę elementy o rankach 0, 1, 2 i wydam pierwszy, to następny nadal ma
rank 1 — nie przesuwa się na 0. Widać to w ex2: po zużyciu trzech
elementów numerycznych JSON dostaje `item_3`, `item_4`, …, a nie
`item_0`, `item_1`.

Gdyby rank był liczony przy `output`, klucze JSON zmieniałyby się po
każdym pobraniu i nie zgadzałyby się z PDF.

### 3.3 Trzy procesory

**`NumericProcessor`** ([data_processor.py:37](../PythonEnd/P06bis/data_processor.py#L37)):

- `_is_number` sprawdza `isinstance(val, (int, float))` i **wyklucza
  `bool`**.
- `validate` akceptuje pojedynczą liczbę albo **niepustą** listę liczb
  (w tym listy mieszane, np. `[1, 2.5]`).
- `ingest` ma sygnaturę
  `int | float | list[int] | list[float] | list[int | float]`.
  Najpierw woła `validate`; przy złych danych rzuca
  `ValueError("Improper numeric data")`. Każdy element zapisuje jako
  string przez `_store`.

**`TextProcessor`** ([data_processor.py:65](../PythonEnd/P06bis/data_processor.py#L65)):

- `validate` akceptuje `str` albo niepustą listę stringów.
- `ingest` przyjmuje `str | list[str]`; każdy element zapisuje osobno.
- `"42"` to **tekst**, nie liczba. `42` to liczba. W przykładzie PDF
  `Trying to validate input '42': False` dla TextProcessor oznacza, że
  podano **int 42**, a nie string `"42"` — apostrofy są tylko częścią
  formatki `f"...'{value}'..."`.

**`LogProcessor`** ([data_processor.py:86](../PythonEnd/P06bis/data_processor.py#L86)):

- `_is_log_dict` wymaga niepustego `dict`, w którym **wszystkie klucze i
  wartości są stringami**.
- `validate` akceptuje taki dict albo niepustą listę takich dictów.
- `ingest` przyjmuje `dict[str, str] | list[dict[str, str]]`.
- `_format_log`: jeśli są klucze `log_level` i `log_message`, zwraca
  `"LEVEL: message"`; w przeciwnym razie skleja pary `"k: v, ..."`.
- Wynik formatowania trafia do kolejki jako jeden string.

### 3.4 Decyzje brzegowe — naucz się ich bronić

| Przypadek | Zachowanie kodu | Dlaczego / Co powiedzieć |
|---|---|---|
| `True`/`False` w Numeric | `validate` = `False` | `bool` jest podklasą `int`, ale logicznie nie jest liczbą. Świadomie go wykluczam, żeby `True` nie zapisało się jako `"True"` wśród liczb. |
| Pusta lista `[]` | `validate` = `False` | `all([])` jest `True` (vacuous truth), więc bez `len(data) > 0` procesor „połknąłby” pustą listę i nic nie zapisał. PDF tego nie testuje; to świadome zaostrzenie. |
| Pusty dict `{}` | `validate` = `False` | „dict string—string” bez par nie ma żadnej treści do przetworzenia. |
| Pusty string `""` w Text | `validate` = `True` | To nadal `str`; PDF mówi „str”, więc nie dodaję filtra „niepusty”. |
| `validate(42)` Text | `False` | `42` to `int`, nie `str`. |
| `validate("42")` Text | `True` | To string; Text ma prawo go przyjąć. |
| `validate("foo")` Numeric | `False` | To nie jest liczba. |
| `ingest("foo")` Numeric bez walidacji | `ValueError` | PDF wymaga wyjątku, gdy ktoś pominie `validate`. |

Na obronie możesz powiedzieć: „Pustą listę i bool traktuję jako
niepoprawne dane numeryczne; jeśli PDF miałby jawnie wymagać
akceptowania boola, to jest jedyne miejsce, gdzie można by dyskutować.
W kodzie jest to spójne: `validate(True)` jest False, a `ingest(True)`
rzuca wyjątek.”

### 3.5 Demo w `main`

`main` ([data_processor.py:124](../PythonEnd/P06bis/data_processor.py#L124)):

- Numeric: `validate(42)` → True, `validate("Hello")` → False; celowe
  `ingest("foo")` → `ValueError`; `ingest([1,2,3,4,5])`; `output` 3 razy
  → ranki 0, 1, 2.
- Text: `validate(42)` → False; `ingest(["Hello","Nexus","World"])`;
  `output` 1 raz → `0: Hello`.
- Log: `validate("Hello")` → False; `ingest` listy dwóch dictów;
  `output` 2 razy → `0: NOTICE: Connection to server`,
  `1: ERROR: Unauthorized access!!`.

Uwaga: Text/Log pokazują tylko **błędne** wywołanie `validate` (tak jak
przykład PDF); poprawne dane są walidowane wewnątrz `ingest`. Jeśli
recenzent chce dosłownie „valid and invalid for each class”, możesz
dopisać dwie linie `print(... validate(...))`, ale output będzie dłuższy
niż przykład. Lepiej nie zmieniać demo przed obroną, chyba że umiesz to
uzasadnić.

### 3.6 Celowy błąd mypy

`data_processor.py:135` woła `num_proc.ingest("foo")`. Mypy zgłasza:

```text
Argument 1 to "ingest" of "NumericProcessor" has incompatible type "str";
expected "int | float | list[int] | list[float] | list[int | float]"
```

To jest **celowe** — PDF ex0 mówi: „Test at least one invalid data item with
the ingest method without prior validation, and check that it raises an
exception. This will leave you with a mypy warning, on purpose.”

Na obronie: „Zostawiam warning, bo to test ścieżki błędu. Runtime’owo
wyjątek jest złapany w `try/except`. Gdybym chciał czysty mypy, dodałbym
`# type: ignore[arg-type]` przy tej linii, ale wtedy ukrywam celowy
test.”

### 3.7 Dlaczego `ingest` ma węższą sygnaturę niż `Any`? (LSP)

To ważne pytanie. Formalnie: `DataProcessor.ingest(self, data: Any)` musi
przyjąć wszystko. `NumericProcessor.ingest` przyjmuje tylko liczby — czyli
jest węższy. Podstawienie obiektu `NumericProcessor` tam, gdzie
spodziewamy się `DataProcessor`, może się wywalić, jeśli ktoś poda string.
To narusza Liskov Substitution Principle.

Co powiedzieć:

> „PDF wprost wymaga, żeby konkretny `ingest` miał sygnaturę dopasowaną
> do przyjmowanych typów. To świadome odejście od LSP na rzecz
> precyzyjnych typów. W runtime zabezpiecza to `validate` albo wyjątek w
> `ingest`. W produkcji zostawiłbym `Any` i walidował w środku, ale to
> ćwiczenie chce wąskich sygnatur.”

Dodatkowo `DataStream` zawsze woła `validate` przed `ingest`, więc w
normalnym przepływie wąski `ingest` dostaje tylko dane, które przeszyły
walidację.

### 3.8 Pytania o ex0

| Pytanie | Odpowiedź |
|---|---|
| Po co ABC? | Wymusza implementację `validate`/`ingest`; nie można utworzyć `DataProcessor()` bez kontraktu. |
| Co się stanie z `DataProcessor()`? | `TypeError`: klasa abstrakcyjna ma niezaimplementowane metody. |
| Po co `@abstractmethod` z `pass`? | `pass` to tylko puste ciało; dekorator mówi Pythonowi, że metoda jest abstrakcyjna. |
| Po co `validate` i `ingest` osobno? | `validate` odpowiada „czy te dane pasują?”, `ingest` wykonuje pracę i może rzucić, jeśli ktoś pominął walidację. |
| Dlaczego `output` rzuca `IndexError`? | PDF nie mówi, co przy pustej kolejce; wybieram jawny błąd zamiast cichego `None`. |
| Dlaczego `pop(0)`? | Kolejka jest mała; `pop(0)` daje FIFO. `deque` wymagałby importu `collections`, a importy są ograniczone do `abc`/`typing`. |
| Dlaczego rank jest nadawany przy `ingest`? | Żeby nie zmieniał się po `output`; PDF pokazuje `item_3` po wcześniejszym zużyciu elementów. |
| Dlaczego `total` nie maleje? | `total` to liczba przyjętych elementów; `remaining` to aktualna kolejka. |
| Po co `name`? | Do czytelnych statystyk w `DataStream`; mogę też wyprowadzić nazwę z klasy, ale w kodzie jest jawny atrybut. |
| Po co `_` w `_storage`, `_counter`? | Konwencja „internal”; nie jest to twarda prywatność. |
| Dlaczego `bool` jest wykluczony? | Bo `True`/`False` to wartości logiczne, nie liczby; `isinstance(True, int)` jest True, więc trzeba to sprawdzić jawnie. |
| Dlaczego pusta lista/dict są odrzucane? | `all([])` jest True; bez `len(...) > 0` procesor połknąłby pusty wkład. Pusty dict nie ma par. |
| Dlaczego `output` zwraca parę? | PDF: „oldest piece of data … along with associated processing rank”. |
| Dlaczego dane są stringami w kolejce? | `output` ma typ `tuple[int, str]`; Numeric konwertuje, Text ma już stringi, Log formatuje. |
| Po co type hints? | Kontrakt i `mypy`; np. `list[tuple[int, str]]` w pluginie. |
| Dlaczego `ex0`–`ex2` nie importują z `data_processor.py`? | Każdy plik jest samodzielnym ćwiczeniem; PDF mówi „single files at the root, each improving on the previous”. Kopiowanie jest świadome. |

---

## 4. `data_stream.py` (ex1)

### 4.1 Kod

`DataStream` ([data_stream.py:124](../PythonEnd/P06bis/data_stream.py#L124)):

```python
class DataStream:
    def __init__(self) -> None:
        self._processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self._processors.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for elem in stream:
            handled = False
            for proc in self._processors:
                if proc.validate(elem):
                    try:
                        proc.ingest(elem)
                    except ValueError as err:
                        print(f"DataStream error - {err}")
                    handled = True
                    break
            if not handled:
                print(
                    "DataStream error - Can't process element "
                    f"in stream: {elem}"
                )

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if not self._processors:
            print("No processor found, no data")
            return
        for proc in self._processors:
            print(
                f"{proc.name}: total {proc.total} items processed, "
                f"remaining {proc.remaining} on processor"
            )
```

### 4.2 Jak to opowiedzieć

> „Dyspozytor ma listę urzędników. Dla każdego dokumentu pyta kolejno
> `validate`. Pierwszy, który mówi True, dostaje `ingest`. Jeśli nikt nie
> przyjmie, drukujemy komunikat błędu i idziemy dalej. Dyspozytor nie pyta
> „czy jesteś NumericProcessor?” — pyta tylko o wspólny interfejs
> `DataProcessor`.”

To jest **polimorfizm podtypowania**: pętla zna typ `DataProcessor`, a
faktyczna metoda `validate`/`ingest` jest wybierana dynamicznie z klasy
konkretnej.

### 4.3 Kontrola outputu

Scenariusz z PDF:

1. `stream` bez procesorów → `No processor found, no data`.
2. Rejestrujemy `NumericProcessor`; pierwsza partia:
   `["Hello world", [3.14,-1,2.71], [log...], 42, ["Hi","five"]]`.
   Numeric przyjmuje 3 elementy z listy + 42 → total 4, remaining 4.
   Trzy elementy, których nikt nie przyjął, dają komunikaty
   `DataStream error - Can't process element in stream: ...`.
3. Rejestrujemy Text i Log; ta sama partia:
   Numeric 8/8, Text 3/3, Log 2/2.
4. Zużywamy 3/2/1: Numeric 8/5, Text 3/1, Log 2/1.

Dlaczego Numeric ma 4, Text 3, Log 2:

- Numeric: `[3.14,-1,2.71]` = 3 + `42` = 1 → 4.
- Text: `"Hello world"` = 1 + `["Hi","five"]` = 2 → 3.
- Log: lista dwóch dictów = 2.

### 4.4 Pytania o ex1

| Pytanie | Odpowiedź |
|---|---|
| Dlaczego DataStream nie sprawdza `isinstance(proc, NumericProcessor)`? | Bo ma używać wspólnego interfejsu `DataProcessor`; inaczej nowy procesor wymagałby zmian w streamie. |
| Dlaczego pierwszy pasujący procesor? | PDF: „route each element to the appropriate data processor”; jeden element ma trafić do jednego procesora. |
| Co, jeśli żaden nie pasuje? | Komunikat `DataStream error - Can't process element in stream: ...`, stream idzie dalej. |
| Dlaczego `validate` przed `ingest`? | `validate` to bramka; `ingest` zakłada poprawne dane, ale i tak rzuca wyjątek dla bezpieczeństwa. |
| Dlaczego `DataStream` łapie `ValueError`? | Żeby zły element nie wywalił całego strumienia; PDF mówi o ochronie strumienia. |
| Dlaczego nie łapie `BaseException`? | `BaseException` łapie też `KeyboardInterrupt`/`SystemExit`; to ukrywanie problemów. |
| Co się dzieje z `handled` po wyjątku w `ingest`? | Element został zaakceptowany przez `validate`, więc traktujemy go jako obsłużony przez ten procesor; błąd jest wypisany. W normalnym działaniu `validate` i `ingest` są zgodne. |
| Dlaczego statystyki są per procesor? | `total`/`remaining` są stanem każdego procesora; stream tylko je odczytuje. |
| Dlaczego `remaining` maleje, a `total` nie? | `output` usuwa z kolejki; `total` to liczba przyjętych elementów. |
| Jak dodać nowy procesor? | Nowa klasa dziedzicząca `DataProcessor` + `register_processor`; `DataStream` bez zmian. |
| Dlaczego `process_stream` przyjmuje `list[Any]`? | Bo strumień może mieć różne typy; to jest sens polimorfizmu. |
| Co, jeśli stream jest pusty? | Pętla nic nie robi; brak błędów; statystyki bez zmian. |

---

## 5. `data_pipeline.py` (ex2)

### 5.1 Protocol i pluginy

```python
class ExportPlugin(Protocol):
    def process_output(self, data: list[tuple[int, str]]) -> None:
        ...

class CSVPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("CSV Output:")
        print(",".join(value for _, value in data))

class JSONPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("JSON Output:")
        body = ", ".join(
            f'"item_{rank}": "{value}"' for rank, value in data
        )
        print("{" + body + "}")
```

`ExportPlugin` to `Protocol` ([data_pipeline.py:124](../PythonEnd/P06bis/data_pipeline.py#L124)).
`CSVPlugin` i `JSONPlugin` **nie dziedziczą** po nim. Wystarczy, że mają
metodę `process_output` o właściwym kształcie. To jest typing
strukturalny (duck typing sprawdzany przez mypy).

`output_pipeline` ([data_pipeline.py:179](../PythonEnd/P06bis/data_pipeline.py#L179)):

```python
def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
    for proc in self._processors:
        extracted: list[tuple[int, str]] = []
        for _ in range(nb):
            if proc.remaining == 0:
                break
            extracted.append(proc.output())
        if extracted:
            plugin.process_output(extracted)
```

- `nb` jest **per procesor**, nie globalnie.
- Pusty procesor nie dostaje wywołania pluginu.
- `output` już usuwa elementy, więc `remaining` maleje.
- Plugin dostaje listę par `(rank, value)` z jednego procesora.

### 5.2 Format CSV i JSON

CSV: nagłówek `CSV Output:` i lista wartości po przecinku, bez ranków.

JSON: nagłówek `JSON Output:` i **jedna** linia:

```json
{"item_3": "42", "item_4": "21", "item_5": "32", "item_6": "42", "item_7": "64"}
```

To jest dokładnie 5 elementów, bo `output_pipeline(5, JSONPlugin())`
pobiera do 5 z każdego procesora. Klucz to `rank` z `output()`, nie
indeks w bieżącej liście.

Po pierwszej partii i CSV:

- Numeric total 4, remaining 1 (rank 3 został).
- Text total 3, remaining 0.
- Log total 2, remaining 0.

Po drugiej partii:

- Numeric total 11, remaining 8 (ranki 3–10).
- Text total 7, remaining 4 (ranki 3–6).
- Log total 4, remaining 2 (ranki 2–3).

JSON 5 elementów:

- Numeric: `item_3` … `item_7`.
- Text: `item_3` … `item_6` (tylko 4, bo tyle zostało).
- Log: `item_2`, `item_3`.

### 5.3 Protocol vs ABC — jak wytłumaczyć

| | ABC | Protocol |
|---|---|---|
| Wymaga dziedziczenia? | Tak — klasa musi po niej dziedziczyć. | Nie — liczy się kształt. |
| Sprawdza w runtime? | `isinstance`/`issubclass` z ABC działają. | Domyślnie nie; `@runtime_checkable` trzeba dodać świadomie. |
| Typowanie | Nominalne. | Strukturalne. |
| Typowy użytek | Hierarchia klas, wspólny kontrakt. | Pluginy, zewnętrzne klasy, duck typing. |

Dlaczego pluginy chcą `Protocol`:

> „Plugin może pochodzić z zewnątrz i nie powinien musieć importować mojej
> klasy `ExportPlugin`. Wystarczy, że ma `process_output`. ABC zmusiłoby
> go do dziedziczenia i uzależniłoby go od mojego kodu. `Protocol` pozwala
> rozszerzać system bez dotykania istniejących klas.”

### 5.4 Ograniczenia CSV/JSON

Kod nie escapuje przecinków, cudzysłowów ani backslashy. PDF mówi
„manually create valid CSV and JSON strings”, ale dane w przykładach nie
zawierają takich znaków. Na obronie:

> „W przykładach z PDF wartości nie mają przecinków ani cudzysłowów, więc
> ręczne sklejanie daje poprawny wynik. Jeśli dane mogłyby je zawierać,
> dodałbym funkcję escapującą: w CSV podwojenie `"` i otoczenie pola
> cudzysłowami, w JSON zamiana `\` na `\\` i `"` na `\"`.”

To pokazuje, że rozumiesz ograniczenie, a nie że o nim nie wiesz.

### 5.5 Pytania o ex2

| Pytanie | Odpowiedź |
|---|---|
| Czemu `ExportPlugin` to `Protocol`, a nie `ABC`? | Bo pluginy są strukturalne; nie muszą dziedziczyć. ABC wymuszałoby dziedziczenie. |
| Czemu CSV/JSON nie dziedziczą po `ExportPlugin`? | Nie muszą; `Protocol` to typing strukturalny. |
| Czemu `Protocol` nie sprawdza w runtime? | `Protocol` bez `@runtime_checkable` służy tylko mypy; w runtime i tak wołamy metodę. |
| Po co `@runtime_checkable`? | Gdybyśmy chcieli `isinstance(plugin, ExportPlugin)` w runtime. Tutaj nie jest potrzebne. |
| Dlaczego bez `json`/`csv`? | PDF ogranicza importy do `abc`/`typing`; formaty budujemy ręcznie. |
| Dlaczego CSV nie ma ranków? | PDF: `CSV Output:` to lista wartości; randki są potrzebne w JSON. |
| Dlaczego JSON ma ranki? | PDF: klucze `item_<rank>`; rank nadany przy `ingest`. |
| Dlaczego `nb` per procesor? | PDF: „consume nb elements from all registered data processors”; limit dotyczy każdego procesora. |
| Dlaczego pomijamy pusty procesor? | Nie ma czego eksportować; PDF nie pokazuje pustych bloków. |
| Co, jeśli `nb` > `remaining`? | Pętla `break` po wyczerpaniu; plugin dostaje to, co zostało. |
| Co, jeśli plugin nie ma `process_output`? | Mypy zgłosi błąd; w runtime `AttributeError`. |
| Jak dodać XML plugin? | Nowa klasa z `process_output`; `DataStream` i `Protocol` bez zmian. |
| Dlaczego `process_output` dostaje listę, a nie pojedynczy element? | Bo plugin eksportuje partię i może wypisać nagłówek formatu raz. |
| Dlaczego `output_pipeline` nie zwraca niczego? | PDF: `-> None`; efektem jest output/eksport. |
| Dlaczego `CSVPlugin`/`JSONPlugin` są w tym samym pliku? | Ćwiczenie wymaga „co najmniej” takich pluginów; mogą być razem z pipeline. |

---

## 6. Strona walki — `ex3/` (Entity Factories and Capabilities)

### 6.1 Pakiet i eksporty

`ex3/__init__.py`:

```python
from .factories import (
    CreatureFactory,
    FlameFactory,
    TransformCreatureFactory,
)

__all__ = [
    "CreatureFactory",
    "FlameFactory",
    "TransformCreatureFactory",
]
```

Widok z zewnątrz ([ex3/__init__.py:1](../PythonEnd/P06bis/ex3/__init__.py#L1)):

- `from ex3 import FlameFactory, TransformCreatureFactory` działa.
- `ex3.Flameling` **nie istnieje**.
- `ex3.Creature` i `ex3.TransformCapability` też nie są eksportowane z
  `__init__`; można je zaimportować z podmodułów
  `ex3.creatures`/`ex3.capabilities`, jeśli potrzebujesz typu do
  adnotacji/`isinstance` (robi to `capacitor.py`).

PDF: „Your ex3 package must only expose the factories, never the concrete
entities.” Twój kod wybrał najbardziej dosłowną wersję: na górze tylko
fabryki.

### 6.2 `Creature` i konkretne encje

`Creature(ABC)` ([ex3/creatures.py:4](../PythonEnd/P06bis/ex3/creatures.py#L4)):

```python
class Creature(ABC):
    def __init__(self, name: str, creature_type: str) -> None:
        self.name: str = name
        self.creature_type: str = creature_type

    def describe(self) -> str:
        return f"{self.name} is a {self.creature_type} type Creature"

    @abstractmethod
    def attack(self) -> str:
        pass
```

- `describe` jest **konkretne** — wspólny kod dla wszystkich.
- `attack` jest **abstrakcyjne** — każda encja musi je zaimplementować.
- `Flameling` zwraca `"Flameling uses Ember!"`, `Pyrodon` —
  `"Pyrodon uses Flamethrower!"`.

### 6.3 `TransformCapability` i wielokrotne dziedziczenie

`TransformCapability(ABC)` ([ex3/capabilities.py:5](../PythonEnd/P06bis/ex3/capabilities.py#L5)):

```python
class TransformCapability(ABC):
    def __init__(self) -> None:
        self._transformed: bool = False

    @abstractmethod
    def transform(self) -> str:
        pass

    @abstractmethod
    def revert(self) -> str:
        pass
```

- **Nie dziedziczy po `Creature`.** To jest celowe.
- `Shiftling` i `Morphagon` dziedziczą po obu:
  `class Shiftling(Creature, TransformCapability)`.
- W `__init__` jawnie wołają `Creature.__init__` i
  `TransformCapability.__init__`:

```python
class Shiftling(Creature, TransformCapability):
    def __init__(self) -> None:
        Creature.__init__(self, "Shiftling", "Normal")
        TransformCapability.__init__(self)
```

Dlaczego jawnie, a nie `super().__init__()`? Bo `Creature.__init__` nie
woła `super().__init__()`, więc kooperacyjny łańcuch MRO nie
zainicjalizowałby `TransformCapability`. MRO dla `Shiftling`:

```text
Shiftling → Creature → TransformCapability → ABC → object
```

`_transformed` zmienia zachowanie `attack`:

- `Shiftling`: normalnie `"Shiftling attacks normally."`, po
  transformacji `"Shiftling performs a boosted strike!"`.
- `Morphagon`: normalnie `"Morphagon attacks normally."`, po
  transformacji `"Morphagon unleashes a devastating morph strike!"`.
- `transform`/`revert` ustawiają `_transformed` i zwracają komunikaty z
  PDF.

### 6.4 Fabryki

`CreatureFactory(ABC)` ([ex3/factories.py:6](../PythonEnd/P06bis/ex3/factories.py#L6)):

```python
class CreatureFactory(ABC):
    @abstractmethod
    def create_base(self) -> Creature:
        pass

    @abstractmethod
    def create_evolved(self) -> Creature:
        pass
```

- `FlameFactory`: `Flameling` / `Pyrodon`.
- `TransformCreatureFactory`: `Shiftling` / `Morphagon`.
- Klient dostaje fabrykę i typ zwracany `Creature`; nie zna konkretnej
  klasy. To jest **abstrakcyjna fabryka**.

### 6.5 `battle.py` i `capacitor.py`

- `battle.py`:
  - `test_factory(factory)` tworzy `base` i `evolved`, wypisuje
    `describe()` i `attack()`.
  - `test_battle(factory_a, factory_b)` tworzy **base** z każdej
    fabryki, wypisuje `describe`, `vs.`, `fight!`, potem ataki.
  - W `main` wywołuje obie fabryki: `FlameFactory` i
    `TransformCreatureFactory`.
- `capacitor.py`:
  - bierze `TransformCreatureFactory`, tworzy base/evolved.
  - dla każdej: `describe`, `attack`, `transform`, `attack` (po zmianie
    stanu), `revert`.
  - `test_transform` sprawdza `isinstance(creature, TransformCapability)`
    i rzuca `TypeError`, gdyby encja nie miała zdolności. To bezpieczne
    zawężenie typu, nie sprawdzanie konkretnej klasy.

### 6.6 Dlaczego `TransformCapability` nie dziedziczy po `Creature`?

To jest pytanie z niebieskiej ramki — pełna odpowiedź jest w sekcji 8.3.
Skrót:

- Nie każda encja ma transformację; `Flameling`/`Pyrodon` jej nie mają.
- Gdyby `transform`/`revert` były w `Creature`, każda encja musiałaby je
  implementować albo byłaby abstrakcyjna.
- Nie dałoby się odróżnić encji transformującej od zwykłej przez
  `isinstance(entity, TransformCapability)`.
- Zdolność to **osobny kontrakt**, który można dołożyć tylko do wybranych
  klas (multiple inheritance/mixin).

### 6.7 Pytania o ex3

| Pytanie | Odpowiedź |
|---|---|
| Po co abstract factory? | Klient mówi „daj base/evolved”, nie „daj Flameling”; łatwo podmienić rodzinę i dodać nową. |
| Dlaczego fabryka zwraca `Creature`? | Bo klient nie ma znać konkretnej klasy; wspólny interfejs to `describe`/`attack`. |
| Dlaczego `battle.py` nie tworzy `Flameling()` bezpośrednio? | Bo test ma sprawdzać interfejs fabryki; konkretne klasy są ukryte. |
| Dlaczego `ex3` eksportuje tylko fabryki? | PDF: „only expose the factories, never the concrete entities”. |
| Dlaczego `capacitor.py` importuje z podmodułów? | Potrzebuje `Creature`/`TransformCapability` do adnotacji i `isinstance`; to typy abstrakcyjne, nie konkretne encje. |
| Dlaczego `TransformCapability` to ABC? | Bo definiuje kontrakt `transform`/`revert`; nie można jej użyć bez implementacji. |
| Dlaczego `Shiftling` dziedziczy po obu? | Bo jest `Creature` i ma zdolność transformacji; to mixin. |
| Dlaczego jawne `__init__` obu baz? | Bo `Creature.__init__` nie woła `super()`, więc MRO nie zainicjalizuje capability. |
| Co to jest MRO? | Kolejność wyszukiwania metod: `Shiftling → Creature → TransformCapability → ABC → object`. |
| Dlaczego `_transformed`? | Stan zdolności; `attack` czyta go, `transform`/`revert` zmieniają. |
| Dlaczego `attack` nie jest w `TransformCapability`? | Bo atak jest częścią `Creature`; zdolność tylko modyfikuje zachowanie. |
| Dlaczego `describe` jest konkretne? | Bo jest takie samo dla wszystkich encji; nie ma sensu duplikować. |
| Dlaczego `creature_type`, a nie `type`? | `type` to nazwa wbudowanej funkcji; lepiej nie przesłaniać. |
| Jak dodać nową rodzinę? | Nowe konkretne klasy + nowa fabryka + eksport fabryki; `battle`/`tournament` używają interfejsów. |
| Jak dodać nową zdolność? | Nowa klasa ABC (np. `HealCapability`) + encje dziedziczące po `Creature` i tej zdolności; nowa strategia może ją sprawdzać. |
| Co, jeśli fabryka zwraca te same obiekty? | Stan `_transformed` przeciekałby między walkami; dlatego `create_base`/`create_evolved` tworzą nowe instancje. |
| Po co `battle.py` tworzy evolved? | Żeby pokazać, że fabryka umie oba warianty; w walce PDF używa base. |
| Dlaczego `capacitor.py` tworzy base i evolved? | PDF wymaga testu obu wariantów zdolności. |

---

## 7. `ex4/` — Abstract Strategy

### 7.1 Kod

`ex4/strategies.py` ([ex4/strategies.py:6](../PythonEnd/P06bis/ex4/strategies.py#L6)):

```python
class InvalidStrategyError(Exception):
    pass


class BattleStrategy(ABC):
    @abstractmethod
    def is_valid(self, entity: Creature) -> bool:
        pass

    @abstractmethod
    def act(self, entity: Creature) -> None:
        pass


class NormalStrategy(BattleStrategy):
    def is_valid(self, entity: Creature) -> bool:
        return isinstance(entity, Creature)

    def act(self, entity: Creature) -> None:
        if not self.is_valid(entity):
            raise InvalidStrategyError(
                f"Invalid Creature '{entity.name}' for this normal strategy"
            )
        print(entity.attack())


class AggressiveStrategy(BattleStrategy):
    def is_valid(self, entity: Creature) -> bool:
        return isinstance(entity, TransformCapability)

    def act(self, entity: Creature) -> None:
        if (
            not self.is_valid(entity)
            or not isinstance(entity, TransformCapability)
        ):
            raise InvalidStrategyError(
                f"Invalid Creature '{entity.name}' "
                "for this aggressive strategy"
            )
        print(entity.transform())
        print(entity.attack())
        print(entity.revert())
```

Dlaczego `AggressiveStrategy.act` sprawdza i `is_valid`, i `isinstance`?
`is_valid` jest częścią kontraktu strategii, a `isinstance` daje mypy
dowód, że `entity` ma `transform`/`revert`. Sama `is_valid` nie zawęża
typu w mypy, bo to wywołanie metody pomocniczej.

`tournament.py` ([tournament.py:10](../PythonEnd/P06bis/tournament.py#L10)):

```python
def battle(
    opponents: list[tuple[CreatureFactory, BattleStrategy]],
) -> None:
    print("*** Tournament ***")
    print(f"{len(opponents)} opponents involved")

    for i in range(len(opponents)):
        for j in range(i + 1, len(opponents)):
            factory_a, strat_a = opponents[i]
            factory_b, strat_b = opponents[j]

            creature_a = factory_a.create_base()
            creature_b = factory_b.create_base()

            print("\n* Battle *")
            print(creature_a.describe())
            print(" vs.")
            print(creature_b.describe())
            print(" now fight!")

            try:
                strat_a.act(creature_a)
                strat_b.act(creature_b)
            except InvalidStrategyError as err:
                print(f"Battle error, aborting tournament: {err}")
                return
```

- Każda para `i < j` walczy raz.
- Turniej tworzy **base** z obu fabryk.
- Strategie są wołane **per encja**, w kolejności: pierwsza, potem druga.
- `InvalidStrategyError` przerywa cały turniej (return).
- Brak `isinstance` na konkretnych klasach; decyzja jest w strategii.

### 7.2 Kontrola outputu

**Tournament 0 (basic):**
`[ (Flameling+Normal), (Shiftling+Aggressive) ]`

- Flameling: `Flameling uses Ember!`
- Shiftling: `Shiftling shifts into a sharper form!`,
  `Shiftling performs a boosted strike!`,
  `Shiftling returns to normal.`

**Tournament 1 (error):**
`[ (Shiftling+Aggressive), (Flameling+Aggressive) ]`

- Shiftling najpierw wykonuje swoje trzy linie.
- Potem Flameling jest niepoprawny dla Aggressive:
  `Battle error, aborting tournament: Invalid Creature 'Flameling' for this aggressive strategy`.

Dlaczego Shiftling zdąży zadziałać przed błędem? Bo turniej woła
`strat_a.act` dla pierwszej encji, a dopiero potem `strat_b.act` dla
drugiej. Gdyby turniej prewalidował całą parę, linii Shiftlinga by nie
było i output nie zgadzałby się z PDF.

### 7.3 Dlaczego turniej nie sprawdza rodzin?

Bo to jest cały sens wzorca Strategy. Turniej zna tylko:

- `CreatureFactory` — żeby dostać encję;
- `BattleStrategy` — żeby wiedzieć, jak walczyć.

Decyzja „jak walczyć” przeniosła się do obiektu strategii. Turniej tylko
orkiestruje pary. Dzięki temu nowa strategia nie wymaga zmian w turnieju.

### 7.4 Pytania o ex4

| Pytanie | Odpowiedź |
|---|---|
| Po co wzorzec Strategy? | Żeby algorytm walki był obiektem; turniej nie musi znać `ifów` dla każdego typu. |
| Gdzie przeniosła się decyzja o walce? | Do `BattleStrategy` (`NormalStrategy`/`AggressiveStrategy`), wybieranej w parze. |
| Co daje to, gdy dodam nową zdolność? | Mogę dodać nową strategię, która ją sprawdza; turniej bez zmian. |
| Dlaczego `is_valid` i `act`? | `is_valid` mówi, czy encja pasuje; `act` wykonuje walkę i ma rzucić wyjątek, jeśli para jest zła. |
| Dlaczego `act` rzuca wyjątek, a nie zwraca False? | PDF wymaga „raise a dedicated exception with a clear message”; wyjątek jest jawny i turniej go łapie. |
| Po co osobny `InvalidStrategyError`? | Dedicated exception: można go złapać selektywnie, bez łapania wszystkich `Exception`. |
| Dlaczego `isinstance(entity, TransformCapability)`? | Sprawdzamy zdolność, nie konkretną rodzinę. |
| Dlaczego `AggressiveStrategy.act` ma jeszcze `isinstance`? | Dla mypy: zawęża typ do `TransformCapability`, żeby `transform`/`revert` były widoczne. |
| Dlaczego turniej nie prewaliduje pary? | Bo w Tournament 1 Shiftling ma najpierw zadziałać, a dopiero potem Flameling rzucić błąd. |
| Dlaczego turniej tworzy base, nie evolved? | Przykład PDF używa base; evolved jest testowane w `battle.py`/`capacitor.py`. |
| Dlaczego nowe instancje dla każdej pary? | Stan `_transformed` nie może przeciekać między walkami. |
| Dlaczego pętla `i < j`? | Każdy z każdym razem, bez powtórzeń i bez walki z samym sobą. |
| Dlaczego bez `itertools`? | Importy ograniczone do `abc`/`typing`; podwójna pętla jest prosta i wystarczająca. |
| Dlaczego `NormalStrategy` działa dla każdej encji? | `isinstance(entity, Creature)` jest True dla każdej encji; po prostu woła `attack`. |
| Co, jeśli `AggressiveStrategy` dostanie Flamelinga? | `is_valid` False; `act` rzuca `InvalidStrategyError`. |
| Co, jeśli strategy jest niepoprawna dla pierwszej encji? | Turniej rzuca wyjątek przed drugą; przerywa. |
| Jak dodać nową strategię? | Nowa klasa `BattleStrategy` + eksport; turniej przyjmuje ją w tuple bez zmian. |
| Co, jeśli dodam nową rodzinę? | Nowa fabryka + encje; strategie działają przez interfejsy. |
| Dlaczego turniej łapie wyjątek i `return`? | PDF: „aborts on an invalid entity-strategy pair”. |
| Dlaczego `main` ma dwa turnieje? | Pierwszy pokazuje sukces, drugi błąd i abort. |
| Dlaczego `opponents` to lista tuple? | Para `(fabryka, strategia)` jest naturalnym zestawem przeciwnika. |
| Dlaczego `battle` nie zwraca wyniku? | PDF: `-> None`; efektem jest output. |

---

## 8. Pytania z niebieskich ramek PDF-a — pełne odpowiedzi

### 8.1 Polimorfizm w `DataStream`

**PDF:** *How does polymorphism allow the DataStream to handle different
data types in the stream without knowing their specific implementations?
What are the benefits of this design approach?*

**Krótko:** `DataStream` trzyma `list[DataProcessor]` i woła `validate`
oraz `ingest` przez wspólny interfejs; konkretna metoda jest wybierana w
runtime. Nie ma `isinstance(proc, NumericProcessor)`.

**Pełna odpowiedź:**

> „`DataStream` nie zna konkretnych klas. W liście ma obiekty typu
> `DataProcessor`. Dla każdego elementu strumienia iteruje po tej liście i
> woła `validate`. Pierwszy procesor, który zwróci `True`, dostaje
> `ingest`. To jest polimorfizm podtypowania: zmienna ma typ bazowy, a
> Python wybiera metodę konkretnej klasy w czasie wykonania.
>
> Korzyści: nowy typ danych dodaję jako nową klasę `DataProcessor` i
> rejestruję ją; `DataStream` się nie zmienia. Każdy procesor ma własną
> logikę walidacji i formatowania, więc stream nie musi znać szczegółów.
> Statystyki też działają przez wspólne properties `total`/`remaining`.
> Kod jest otwarty na rozszerzenia i łatwiej go testować.”

**Gdyby ktoś dopytał:** „A co, jeśli nowy typ nie pasuje do żadnego
procesora?” — wtedy stream wypisuje `DataStream error - Can't process
element in stream: ...` i idzie dalej; nie wywala całego strumienia.

**Wskaż:** [data_stream.py:131](../PythonEnd/P06bis/data_stream.py#L131)
(`process_stream`) i [data_processor.py:23](../PythonEnd/P06bis/data_processor.py#L23)
(abstrakcyjne `validate`/`ingest`).

### 8.2 ABC vs Protocol

**PDF:** *DataProcessor is an ABC and ExportPlugin is a Protocol. Both
constrain what a class must provide. What is the actual difference, and
why does a plugin system want the second one?*

**Krótko:** ABC to dziedziczenie nominalne — klasa musi po niej
dziedziczyć. Protocol to typing strukturalny — liczy się tylko kształt
metody. Pluginy chcą Protocol, bo nie muszą importować ani dziedziczyć po
twojej klasie.

**Pełna odpowiedź:**

> „ABC wymaga dziedziczenia. `NumericProcessor` musi dziedziczyć po
> `DataProcessor` i zaimplementować `validate`/`ingest`. ABC blokuje
> instancjonowanie, dopóki metody abstrakcyjne nie są nadpisane. To jest
> kontrakt nominalny.
>
> `Protocol` opisuje tylko kształt: `ExportPlugin` mówi, że wystarczy
> metoda `process_output(data: list[tuple[int, str]]) -> None`. Klasa
> `CSVPlugin` nie musi po nim dziedziczyć; mypy sprawdza zgodność
> strukturalnie. W runtime `Protocol` bez `@runtime_checkable` nie
> wykonuje `isinstance`; to jest sprawdzenie statyczne.
>
> Plugin system chce Protocol, bo plugin może pochodzić z zewnątrz i nie
> powinien znać mojej klasy `ExportPlugin`. Wystarczy, że ma odpowiednią
> metodę. ABC zmusiłoby go do importu i dziedziczenia, czyli do
> sprzężenia z moim kodem.”

**Dopowiedzenie:** „Dlaczego nie `@runtime_checkable`?” — bo runtime
sprawdzanie nie jest tu potrzebne; `output_pipeline` po prostu woła
`plugin.process_output(...)`. Gdybym chciał `isinstance(plugin,
ExportPlugin)`, musiałbym dodać `@runtime_checkable`.

**Wskaż:** [data_pipeline.py:124](../PythonEnd/P06bis/data_pipeline.py#L124)
(`Protocol`) i [data_processor.py:5](../PythonEnd/P06bis/data_processor.py#L5)
(`ABC`).

### 8.3 Capability nie jest `Creature`

**PDF:** *A capability is an abstract class deliberately not a Creature.
What would break, or become impossible, if you had put transform and
revert on the Creature base class instead?*

**Krótko:** Każda encja, także `Flameling`/`Pyrodon`, musiałaby
implementować `transform`/`revert`; nie dałoby się odróżnić encji
transformującej od zwykłej przez `isinstance` i zdolność straciłaby sens
jako osobny kontrakt.

**Pełna odpowiedź:**

> „Gdyby `transform`/`revert` były w `Creature`, to każda encja musiałaby
> je zaimplementować. `Flameling` i `Pyrodon` nie potrafią się
> transformować, więc albo musiałyby dostać puste/metodyczne
> implementacje, albo zostałyby abstrakcyjne i nie dałoby się ich
> utworzyć. To łamie zasadę, że zdolność nie jest wymuszana na całej
> hierarchii.
>
> Co więcej, `isinstance(entity, TransformCapability)` przestałoby
> cokolwiek odróżniać: każda encja byłaby `TransformCapability`, bo
> dziedziczyłaby po `Creature`, która miałaby te metody. Strategia
> `AggressiveStrategy` nie mogłaby sprawdzić „czy ta encja ma zdolność”,
> bo wszystkie by ją miały. Zdolność jako osobna klasa pozwala wskazać
> tylko te encje, które naprawdę transformują.”

**Dopowiedzenie:** „Czy to nie jest multiple inheritance, który bywa
zły?” — to jest mixin: mała, samodzielna zdolność. W tym ćwiczeniu PDF
wprost chce takiego modelu. Alternatywą byłaby kompozycja (encja ma
obiekt `Transformer`), ale wtedy nie mielibyśmy
`isinstance(entity, TransformCapability)` w tej samej formie.

**Wskaż:** [ex3/capabilities.py:5](../PythonEnd/P06bis/ex3/capabilities.py#L5)
(`TransformCapability`) i [ex4/strategies.py:33](../PythonEnd/P06bis/ex4/strategies.py#L33)
(`is_valid` Aggressive).

### 8.4 Gdzie przeniosła się decyzja o walce?

**PDF:** *The tournament code never checks which family an entity belongs
to, yet each one fights differently. Where did that decision move to, and
what does that buy you the day a new capability is added?*

**Krótko:** Decyzja przeniosła się do `BattleStrategy`. Turniej zna tylko
`CreatureFactory` i `BattleStrategy`, a nie rodziny. Nowa zdolność to
nowa strategia — turniej się nie zmienia.

**Pełna odpowiedź:**

> „Turniej nie pyta, czy to `Flameling` czy `Shiftling`. Dostaje pary
> `(fabryka, strategia)` i woła `act` na strategii. Różnica w walce jest
> w obiekcie strategii: `NormalStrategy` po prostu atakuje,
> `AggressiveStrategy` sprawdza `TransformCapability`, transformuje,
> atakuje i wraca. Turniej tylko orkiestruje pary.
>
> Gdy dodam nową zdolność, np. `HealCapability`, mogę dopisać nową
> strategię, która sprawdza tę zdolność przez `isinstance`. Turniej nadal
> nie musi wiedzieć o żadnej rodzinie ani o nowej zdolności; nadal
> przyjmuje listę par i woła `act`. To jest otwarte na rozszerzenia i
> izoluje zmianę w nowej klasie.”

**Dopowiedzenie:** „A gdy dodam nową rodzinę?” — nowe konkretne klasy +
nowa fabryka; turniej i strategie działają przez interfejsy, o ile encje
spełniają kontrakt `Creature` (i ewentualnie zdolności).

**Wskaż:** [tournament.py:10](../PythonEnd/P06bis/tournament.py#L10)
(`battle`) i [ex4/strategies.py:20](../PythonEnd/P06bis/ex4/strategies.py#L20).

---

## 9. Rozszerzone Q&A — pytania, które mogą zadać poza ramkami

### 9.1 ABC, typy, mypy

**Q: Czym różni się ABC od zwykłej klasy?**
A: ABC nie pozwala utworzyć instancji, dopóki wszystkie metody
`@abstractmethod` nie są zaimplementowane. Zwykła klasa pozwala.

**Q: Po co `@abstractmethod` z `pass`?**
A: `pass` to puste ciało; dekorator rejestruje metodę jako wymaganą.
Podklasa musi ją nadpisać.

**Q: Co się stanie, gdy utworzę `DataProcessor("x")`?**
A: `TypeError`, bo klasa ma niezaimplementowane metody abstrakcyjne.

**Q: Dlaczego `validate` ma `Any`, a `ingest` w podklasach jest węższy?**
A: PDF wymaga węższych sygnatur u konkretnych procesorów. `validate` musi
przyjąć każdy typ, żeby móc powiedzieć True/False. `ingest` wie, co
przyjmuje. To świadome odejście od LSP (patrz 3.7).

**Q: Co to jest LSP?**
A: Liskov Substitution Principle: obiekt podklasy powinien dać się użyć
tam, gdzie oczekujemy obiektu bazowego. Węższy `ingest` formalnie to
narusza, ale PDF tego wymaga; runtime zabezpiecza `validate` i wyjątek.

**Q: Dlaczego mypy pokazuje błąd w `data_processor.py`?**
A: Bo `ingest("foo")` to celowy test złej ścieżki; PDF mówi, że to ma
zostawić warning. Runtime łapie `ValueError`.

**Q: Jak usunąć ten warning?**
A: `# type: ignore[arg-type]` przy tej linii. Ale to ukrywa celowy test;
na obronie lepiej wyjaśnić, dlaczego warning jest.

**Q: Dlaczego importy to tylko `abc` i `typing`?**
A: Takie jest ograniczenie PDF; nie używamy `json`, `csv`, `dataclasses`,
`enum`, `itertools` ani bibliotek zewnętrznych.

**Q: Dlaczego Python 3.10+?**
A: Kod używa `X | Y`, `list[int]`, `tuple[int, str]` i `Protocol` — to
jest dostępne od 3.10 (część wcześniej, ale taki jest kontrakt).

**Q: Po co type hints?**
A: Kontrakt i mypy; np. `output` zwraca `tuple[int, str]`, plugin
przyjmuje `list[tuple[int, str]]`, a `DataStream` trzyma
`list[DataProcessor]`.

**Q: Co to jest duck typing?**
A: „If it walks like a duck…” — liczy się zestaw metod, nie klasa.
`CSVPlugin` ma `process_output`, więc pasuje do `Protocol`.

**Q: Co to jest typing strukturalny?**
A: Zgodność po kształcie (metodach/atrybutach), a nie po dziedziczeniu.
`Protocol` jest strukturalny; ABC jest nominalny.

**Q: Co to jest MRO?**
A: Kolejność wyszukiwania metod w wielokrotnym dziedziczeniu, np.
`Shiftling → Creature → TransformCapability → ABC → object`.

**Q: Dlaczego `Shiftling` jawnie woła `Creature.__init__` i `TransformCapability.__init__`?**
A: Bo `Creature.__init__` nie woła `super()`, więc zwykły łańcuch MRO nie
zainicjalizowałby zdolności. Jawne wywołania są przewidywalne.

**Q: Dlaczego `name`, a nie `type` jako atrybut encji?**
A: `type` to wbudowana funkcja; `creature_type` nie przesłania nazwy.

### 9.2 Kolejka, `output`, rank

**Q: Dlaczego `output` zwraca parę?**
A: PDF: „oldest piece of data … along with the associated processing
rank”.

**Q: Dlaczego rank rośnie przy `ingest`, a nie przy `output`?**
A: Żeby numer był stały dla elementu; jeśli liczyć przy `output`, numer
zmieniałby się po każdym pobraniu i JSON `item_3`… nie zgadzałby się z
PDF.

**Q: Dlaczego `total` nie maleje?**
A: To liczba przyjętych elementów; `remaining` to długość kolejki.

**Q: Dlaczego `pop(0)`?**
A: FIFO. Lista jest mała; `deque` wymagałby importu `collections`.

**Q: Co, jeśli `output` wywoła się na pustej kolejce?**
A: `IndexError` z komunikatem. To jawny błąd; PDF nie każe zwracać
`None`.

**Q: Dlaczego dane są stringami?**
A: Typ `output` to `tuple[int, str]`; Numeric konwertuje liczby, Text ma
stringi, Log formatuje.

**Q: Dlaczego Text akceptuje `"42"`, a Numeric akceptuje `42`?**
A: To różne typy. Text przyjmuje stringi; Numeric przyjmuje liczby.
W przykładzie PDF `Trying to validate input '42': False` dla Text chodzi
o int 42 (apostrofy to formatka), a nie o string `"42"`.

**Q: Dlaczego Numeric odrzuca `True`?**
A: `bool` jest podklasą `int`, ale semantycznie to wartość logiczna. W
kodzie `validate(True)` jest False, `ingest(True)` rzuca.

**Q: Dlaczego pusta lista/dict są odrzucane?**
A: `all([])` jest True; bez `len(...) > 0` procesor połknąłby pusty
wkład. Pusty dict nie ma par.

**Q: Dlaczego Log wymaga stringów w wartości?**
A: PDF: „dict of string key-value pairs”. Format `LEVEL: message` i
fallback `k: v` zakładają stringi.

**Q: Dlaczego Log ma fallback na inne klucze?**
A: PDF mówi ogólnie o dict string—string; `log_level`/`log_message` to
najczęstszy kształt, ale fallback nie wywala się na innym dict.

### 9.3 DataStream

**Q: Dlaczego `DataStream` nie sprawdza konkretnych klas?**
A: Bo to zniszczyłoby polimorfizm; nowy procesor wymagałby zmiany
streamu. Stream używa tylko `DataProcessor`.

**Q: Dlaczego pierwszy pasujący procesor, a nie wszystkie?**
A: Jeden element ma trafić do jednego właściwego procesora; PDF mówi
„route each element to the appropriate data processor”.

**Q: Dlaczego `DataStream` łapie `ValueError`?**
A: Żeby zły element nie wywalił całego strumienia. PDF: „Exception
handling should protect the data streams from corruption.”

**Q: Dlaczego nie łapie `Exception`/`BaseException`?**
A: Łapanie wszystkiego ukrywa błędy; `BaseException` łapie też
`KeyboardInterrupt`/`SystemExit`. Łapiemy konkretny wyjątek, który
rozróżniamy.

**Q: Dlaczego `handled` jest ustawione po wyjątku z `ingest`?**
A: Element przeszedł `validate` tego procesora, więc należy do niego;
błąd jest wypisany. W praktyce `validate` i `ingest` są zgodne.

**Q: Co, jeśli strumień ma element, którego nikt nie akceptuje?**
A: `DataStream error - Can't process element in stream: ...`, pętla
idzie dalej.

**Q: Jak dodać nowy procesor?**
A: Nowa klasa dziedzicząca `DataProcessor` + `register_processor`. Stream
bez zmian. Przykład w sekcji 10.1.

### 9.4 Pipeline, Protocol, formaty

**Q: Dlaczego pluginy nie dziedziczą po `ExportPlugin`?**
A: Bo to `Protocol`; wystarczy metoda `process_output`. Dziedziczenie
zwiększyłoby sprzężenie.

**Q: Dlaczego `Protocol` nie ma `@runtime_checkable`?**
A: Nie używamy `isinstance(plugin, ExportPlugin)` w runtime; wołamy
metodę. `@runtime_checkable` byłoby potrzebne tylko do runtime-checku.

**Q: Dlaczego nie używamy `json`/`csv`?**
A: Importy ograniczone do `abc`/`typing`; PDF mówi „manually create valid
CSV and JSON strings”.

**Q: Dlaczego CSV nie ma ranków, a JSON ma?**
A: PDF: CSV to `CSV Output:` + wartości; JSON to klucze `item_<rank>`.
Rank jest dostępny w parach `(rank, value)`.

**Q: Dlaczego JSON ma 5 elementów w przykładzie Numeric?**
A: Po drugiej partii Numeric ma 8 elementów (ranki 3–10);
`output_pipeline(5)` pobiera 5 → `item_3`…`item_7`.

**Q: Dlaczego Text ma 4 elementy w JSON, a nie 5?**
A: Po drugiej partii Text ma 4 elementy (ranki 3–6); limit `nb=5` nie
tworzy danych, więc wyjdzie 4.

**Q: Co, jeśli dane mają przecinek/cudzysłów?**
A: Ręczny CSV/JSON ich nie escapuje; w przykładach ich nie ma. W
produkcji dodałbym escaping (patrz 5.4).

**Q: Dlaczego `output_pipeline` nie zwraca listy?**
A: PDF: `-> None`; efektem jest wywołanie pluginu (output). Zwracanie
nie jest wymagane.

**Q: Jak dodać nowy plugin?**
A: Nowa klasa z `process_output`; wywołaj `output_pipeline(nb, NowyPlugin())`.
`DataStream`/`Protocol` bez zmian. Przykład w 10.2.

### 9.5 Fabryki i zdolności

**Q: Dlaczego `CreatureFactory` to ABC?**
A: Żeby wymusić `create_base`/`create_evolved`; nie można utworzyć
fabryki bez tych metod.

**Q: Dlaczego fabryka zwraca `Creature`, a nie konkretny typ?**
A: Klient nie ma znać konkretnej klasy; wspólny interfejs to
`describe`/`attack`.

**Q: Dlaczego `battle.py` nie tworzy `Flameling()` bezpośrednio?**
A: Bo test ma sprawdzać fabrykę; konkretne encje są ukryte w pakiecie.

**Q: Dlaczego `ex3` eksportuje tylko fabryki?**
A: PDF: „only expose the factories, never the concrete entities”.
`ex3.Flameling` ma nie istnieć.

**Q: Dlaczego `capacitor.py` importuje z `ex3.creatures`/`ex3.capabilities`?**
A: Potrzebuje abstrakcyjnych typów `Creature`/`TransformCapability` do
adnotacji i `isinstance`; to nie są konkretne encje.

**Q: Dlaczego `TransformCapability` nie dziedziczy po `Creature`?**
A: Patrz 8.3. To zdolność, nie rodzina; nie każda encja ją ma.

**Q: Dlaczego multiple inheritance?**
A: Żeby połączyć tożsamość (`Creature`) ze zdolnością
(`TransformCapability`). To mixin; mała, samodzielna klasa.

**Q: Dlaczego `TransformCapability` ma stan `_transformed`?**
A: Bo `attack` ma się zmieniać po transformacji; `transform`/`revert`
ustawiają flagę.

**Q: Dlaczego `transform`/`revert` zwracają string?**
A: Żeby `capacitor.py` mógł je wypisać; PDF pokazuje komunikaty.

**Q: Dlaczego `Creature.describe` jest konkretne?**
A: Jest takie samo dla wszystkich; nie ma sensu duplikować w każdej
podklasie.

**Q: Dlaczego `attack` jest abstrakcyjne?**
A: Każda encja atakuje inaczej; PDF wymaga „abstract method attack”.

**Q: Jak dodać nową rodzinę?**
A: Nowe konkretne klasy + nowa fabryka + eksport fabryki. `battle` i
`tournament` używają fabryk/interfejsów. Przykład w 10.3.

**Q: Jak dodać nową zdolność?**
A: Nowa klasa ABC + encje dziedziczące po `Creature` i niej; nowa
strategia może ją sprawdzać. Turniej bez zmian.

**Q: Co, jeśli fabryka zwraca te same obiekty?**
A: Stan `_transformed` przeciekałby między walkami; dlatego fabryki
tworzą nowe instancje przy każdym `create_*`.

### 9.6 Strategie i turniej

**Q: Po co `BattleStrategy` to ABC?**
A: Wymusza `is_valid`/`act`; nie można utworzyć strategii bez tych metod.

**Q: Dlaczego `act` ma rzucać wyjątek, a nie zwracać bool?**
A: PDF: „If act is called with an entity the strategy is not valid for,
raise a dedicated exception with a clear message.”

**Q: Dlaczego `InvalidStrategyError` dziedziczy po `Exception`?**
A: To zwykły wyjątek aplikacyjny; turniej może go złapać selektywnie.

**Q: Dlaczego `AggressiveStrategy.is_valid` sprawdza `TransformCapability`?**
A: Bo strategia ma być „suitable for entities with the transform
capability”; nie sprawdzamy konkretnej rodziny.

**Q: Dlaczego `NormalStrategy.is_valid` sprawdza `Creature`?**
A: Każda encja w systemie to `Creature`; to defensywny runtime check.
Parametr ma typ `Creature`, więc dla poprawnych encji zawsze True.

**Q: Dlaczego `AggressiveStrategy.act` ma `or not isinstance(...)`?**
A: `is_valid` nie zawęża typu w mypy; `isinstance` daje dowód, że
`transform`/`revert` istnieją.

**Q: Dlaczego turniej nie prewaliduje pary?**
A: Bo `Tournament 1` ma najpierw pokazać akcje Shiftlinga, a dopiero
potem błąd Flamelinga. Prewalidacja usunęłaby trzy linie i output nie
zgadzałby się z PDF.

**Q: Dlaczego turniej tworzy base, nie evolved?**
A: Przykład PDF używa base. Evolved jest testowane w `battle.py` i
`capacitor.py`.

**Q: Dlaczego turniej przerywa po błędzie?**
A: PDF: „aborts on an invalid entity-strategy pair”. Kod łapie wyjątek,
wypisuje komunikat i `return`.

**Q: Co, jeśli jest 3 przeciwników?**
A: Pętla `i < j` tworzy każdą parę raz: (0,1), (0,2), (1,2). Każda para
dostaje nowe encje z fabryk.

**Q: Dlaczego bez `itertools`?**
A: Importy ograniczone do `abc`/`typing`; podwójna pętla jest prosta.

**Q: Gdzie jest `isinstance` w ex4?**
A: Tylko w strategiach: `NormalStrategy` sprawdza `Creature`,
`AggressiveStrategy` — `TransformCapability`. Nigdy konkretna rodzina.

**Q: Co, jeśli nowa strategia potrzebuje nowej zdolności?**
A: Nowa klasa `BattleStrategy` + `isinstance(entity, NowaCapability)`;
turniej bez zmian.

---

## 10. Zadania „na żywo” — jak rozszerzać kod

To jest najważniejsza część obrony: PDF mówi, że możesz być poproszony
o nowy typ danych, nową rodzinę encji albo nową strategię. Poniżej
szkice. Nie musisz ich wklejać teraz — masz umieć je napisać na żywo.

### 10.1 Nowy procesor: `BoolProcessor`

Do `data_stream.py` (albo `data_processor.py`/`data_pipeline.py`):

```python
class BoolProcessor(DataProcessor):
    def __init__(self) -> None:
        super().__init__("Bool Processor")

    def validate(self, data: Any) -> bool:
        if isinstance(data, bool):
            return True
        return (
            isinstance(data, list)
            and len(data) > 0
            and all(isinstance(item, bool) for item in data)
        )

    def ingest(self, data: bool | list[bool]) -> None:
        if not self.validate(data):
            raise ValueError("Improper boolean data")
        values = data if isinstance(data, list) else [data]
        for value in values:
            self._store(str(value))
```

Rejestracja:

```python
stream.register_processor(BoolProcessor())
```

Co się zmieniło: nowa klasa + jedna linia rejestracji.
Co się **nie** zmieniło: `DataStream.process_stream`,
`print_processors_stats`, `output_pipeline`, pluginy.

Ważne: `NumericProcessor` odrzuca `True`, więc kolejność rejestracji nie
kradnie booli Numericowi. Jeśli rejestrujesz `BoolProcessor` przed
`NumericProcessor`, to bool pójdzie do Bool, a liczby do Numeric — oba
warianty są OK, o ile umiesz to wyjaśnić.

### 10.2 Nowy plugin: `XMLPlugin`

Do `data_pipeline.py`:

```python
class XMLPlugin:
    def process_output(self, data: list[tuple[int, str]]) -> None:
        print("XML Output:")
        print("<items>")
        for rank, value in data:
            print(f'  <item rank="{rank}">{value}</item>')
        print("</items>")
```

Użycie:

```python
stream.output_pipeline(2, XMLPlugin())
```

Co się zmieniło: nowa klasa. `DataStream`/`Protocol` bez zmian.
Uwaga: prawdziwy XML wymaga escapowania `&`, `<`, `>`; w demo dane ich
nie mają. Na obronie powiedz, że w produkcji dodałbyś escaping.

### 10.3 Nowa rodzina: `Aqualing` / `Tideon` + `AquaFactory`

W `ex3/creatures.py`:

```python
class Aqualing(Creature):
    def __init__(self) -> None:
        super().__init__("Aqualing", "Water")

    def attack(self) -> str:
        return f"{self.name} uses Water Gun!"


class Tideon(Creature):
    def __init__(self) -> None:
        super().__init__("Tideon", "Water")

    def attack(self) -> str:
        return f"{self.name} uses Hydro Pump!"
```

W `ex3/factories.py`:

```python
class AquaFactory(CreatureFactory):
    def create_base(self) -> Creature:
        return Aqualing()

    def create_evolved(self) -> Creature:
        return Tideon()
```

W `ex3/__init__.py` dodaj `AquaFactory` do importu i `__all__`.
W `battle.py`:

```python
aqua_factory = AquaFactory()
test_factory(aqua_factory)
test_battle(flame_factory, aqua_factory)
```

W `tournament.py`:

```python
battle([
    (flame_factory, normal),
    (aqua_factory, normal),
    (transform_factory, aggressive),
])
```

Co się zmieniło: nowe encje + fabryka + eksport + użycie.
Co się **nie** zmieniło: `test_factory`, `test_battle`, `battle` w
turnieju, strategie. `AggressiveStrategy` odrzuci `Aqualing`, bo nie ma
`TransformCapability` — to jest poprawne.

### 10.4 Nowa strategia: `DefensiveStrategy`

W `ex4/strategies.py`:

```python
class DefensiveStrategy(BattleStrategy):
    def is_valid(self, entity: Creature) -> bool:
        return isinstance(entity, Creature)

    def act(self, entity: Creature) -> None:
        if not self.is_valid(entity):
            raise InvalidStrategyError(
                f"Invalid Creature '{entity.name}' for defensive strategy"
            )
        print(f"{entity.name} braces for impact.")
        print(entity.attack())
```

W `ex4/__init__.py` dodaj `DefensiveStrategy` do importu i `__all__`.
W `tournament.py`:

```python
defensive = DefensiveStrategy()
battle([
    (flame_factory, defensive),
    (transform_factory, aggressive),
])
```

Co się zmieniło: nowa klasa + użycie. `battle` w turnieju bez zmian.

### 10.5 Nowa zdolność: `HealCapability`

W `ex3/capabilities.py`:

```python
class HealCapability(ABC):
    def __init__(self) -> None:
        self._healed: bool = False

    @abstractmethod
    def heal(self) -> str:
        pass

    @abstractmethod
    def revert_heal(self) -> str:
        pass
```

Nowa encja, np. `Venomaw`, dziedziczy po `Creature` i
`HealCapability`, implementuje `attack`, `heal`, `revert_heal`. Nowa
fabryka zwraca base/evolved. Nowa strategia `HealingStrategy` sprawdza
`isinstance(entity, HealCapability)`. Turniej bez zmian.

Wniosek na obronie: **nowa zdolność nie wymaga zmian w turnieju**; wymaga
nowej encji/fabryki i — jeśli chcesz jej użyć w walce — nowej strategii,
która ją sprawdza.

### 10.6 Tabela „co się zmienia”

| Zadanie | Pliki, które się zmieniają | Pliki, które się nie zmieniają |
|---|---|---|
| Nowy `DataProcessor` | nowa klasa + rejestracja | `DataStream.process_stream`, stats, pipeline |
| Nowy plugin | nowa klasa + wywołanie | `Protocol`, `DataStream`, `output_pipeline` |
| Nowa rodzina encji | `creatures.py`, `factories.py`, `ex3/__init__.py`, ewentualnie `battle`/`tournament` | strategie, logika turnieju |
| Nowa strategia | `strategies.py`, `ex4/__init__.py`, ewentualnie `tournament` | `battle` w turnieju, fabryki |
| Nowa zdolność | `capabilities.py`, nowe encje, fabryka, nowa strategia | turniej |
| Nowy format eksportu | nowa klasa `process_output` | `DataProcessor`, `ExportPlugin` |

Ta tabela to odpowiedź na pytanie „co ci to daje?”: **zmiana jest
lokalna**.

---

## 11. Jak opowiedzieć projekt w 5 minut

1. **Cel (30 s):** „Projekt pokazuje, jak budować systemy, w których
   wołający zna tylko interfejsy, a nie konkretne klasy. To ABC,
   polimorfizm, Protocol, abstract factory, capability i strategy.”
2. **Data plane (90 s):** „`DataProcessor` ma `validate`/`ingest`/`output`.
   Trzy procesory mają własne reguły. `DataStream` trzyma listę
   `DataProcessor` i routuje elementy przez `validate`. `data_pipeline`
   dodaje `ExportPlugin` jako Protocol i pluginy CSV/JSON.
   `output_pipeline` pobiera `nb` elementów z każdego procesora i przekazuje
   pluginowi.”
3. **Combat plane (90 s):** „`Creature` to ABC z `describe`/`attack`.
   `TransformCapability` to osobna zdolność, nie dziedziczy po `Creature`;
   `Shiftling`/`Morphagon` dziedziczą po obu. Fabryki tworzą base/evolved
   bez ujawniania klas. `BattleStrategy` decyduje, jak walczyć; turniej
   tylko orkiestruje pary.”
4. **Wzorce i wnioski (90 s):** „ABC kontra Protocol: nominalne kontra
   strukturalne. Fabryka: kto tworzy obiekty. Capability: kto ma
   zdolność. Strategy: kto decyduje o algorytmie. Wszystkie cztery
   kierują decyzję do obiektu, a nie do `if` w wołającym.”
5. **Zamknięcie (30 s):** „Dzięki temu nowy procesor, plugin, rodzina,
   zdolność albo strategia to nowa klasa, a nie zmiana istniejącego
   kodu. To jest otwarte na rozszerzenia.”

---

## 12. Pułapki — czego nie mówić

- ❌ „`isinstance` jest tylko w strategii.” — Jest też w `validate` i w
  `capacitor.py`. Poprawnie: „`isinstance` sprawdza dane/zdolność, a nie
  konkretne rodziny w routingu/turnieju.”
- ❌ „`Protocol` sprawdza w runtime.” — Domyślnie nie; tylko
  `@runtime_checkable`.
- ❌ „`bool` to liczba.” — W kodzie jest świadomie odrzucany.
- ❌ „Pusta lista jest poprawna.” — W kodzie jest odrzucana.
- ❌ „Rank to indeks w kolejce.” — Rank jest nadawany przy `ingest`.
- ❌ „`total` maleje po `output`.” — Maleje `remaining`.
- ❌ „`DataStream` zna `NumericProcessor`.” — Zna tylko `DataProcessor`.
- ❌ „`ex3` eksportuje `Flameling`.” — Eksportuje tylko fabryki.
- ❌ „`TransformCapability` dziedziczy po `Creature`.” — Nie.
- ❌ „`AggressiveStrategy` sprawdza `Flameling`.” — Sprawdza
  `TransformCapability`.
- ❌ „Turniej prewaliduje parę.” — Nie; walidacja jest per encja w `act`.
- ❌ „CSV/JSON są w pełni escapowane.” — Nie; przykłady tego nie
  wymagają, ale trzeba umieć powiedzieć, jak to zrobić.
- ❌ „Błąd mypy to bug.” — To celowy test z PDF ex0.
- ❌ „Użyłem `json`/`csv`/`dataclasses`.” — Nie; importy są ograniczone.
- ❌ „Fabryka zwraca ten sam obiekt.” — Tworzy nowy przy każdym
  `create_*`.
- ❌ „`Creature.__init__` woła `super()`.” — Nie; dlatego
  `Shiftling`/`Morphagon` jawnie inicjalizują obie bazy.
- ❌ „`DataStream` łapie wszystkie wyjątki.” — Tylko `ValueError`.
- ❌ „`output_pipeline` zużywa `nb` globalnie.” — Per procesor.
- ❌ „Plugin musi dziedziczyć po `ExportPlugin`.” — Nie; to `Protocol`.

---

## 13. Weryfikacja — jak sprawdzić, że wszystko działa

```bash
cd ~/Documents/42Warsaw/M2/PythonEnd/P06bis

python3 data_processor.py
python3 data_stream.py
python3 data_pipeline.py
python3 battle.py
python3 capacitor.py
python3 tournament.py

flake8 --max-line-length=79 \
  data_processor.py data_stream.py data_pipeline.py \
  battle.py capacitor.py tournament.py ex3 ex4

mypy --strict --python-version 3.10 \
  data_processor.py data_stream.py data_pipeline.py \
  battle.py capacitor.py tournament.py ex3 ex4
```

Stan po moim sprawdzeniu:

- Wszystkie 6 skryptów kończy się kodem 0.
- `flake8` czysty.
- `mypy --strict` ma **jeden** błąd: celowy `ingest("foo")` w
  `data_processor.py:135`.
- `data_pipeline.py` ma poprawione `CSV Output:` (wcześniej `CVS`).
- Poprawka CSV jest lokalna; jeśli jeszcze nie zrobiłeś commita:

```bash
git add data_pipeline.py
git commit -m "Fix CSV output label"
git push
```

Uwagi:

- Nie oddawaj `P06bis.zip` — jest nieaktualny (stary `CVS`), zawiera
  `.git` i `.mypy_cache`. Oddaj przez git.
- `Python_Modules/P06bis` to stary, zepsuty szkielet; nie używaj.
- `P06bis.zip` w `PythonEnd` to tylko lokalny artefakt, nie źródło prawdy.

---

## 14. Ostatnie 10 minut przed obroną

- [ ] Umiem narysować dwie hierarchie: `DataProcessor → Numeric/Text/Log`
  oraz `Creature → Flameling/Pyrodon`, `Creature + TransformCapability →
  Shiftling/Morphagon`.
- [ ] Umiem narysować fabryki i strategie.
- [ ] Umiem powiedzieć, czym różni się ABC od Protocol.
- [ ] Umiem powiedzieć, dlaczego `TransformCapability` nie dziedziczy po
  `Creature`.
- [ ] Umiem powiedzieć, gdzie przeniosła się decyzja o walce.
- [ ] Umiem wyjaśnić, dlaczego turniej nie prewaliduje pary.
- [ ] Umiem wyjaśnić rank, `total`/`remaining`, FIFO.
- [ ] Umiem wyjaśnić, dlaczego `bool` i pusta lista są odrzucane.
- [ ] Umiem wyjaśnić celowy błąd mypy.
- [ ] Umiem dodać nowy procesor, plugin, rodzinę, zdolność i strategię.
- [ ] Uruchomiłem wszystkie 6 skryptów i widziałem output.
- [ ] `flake8` czysty; mypy ma tylko celowy błąd.
- [ ] Wiem, że `ex3` eksportuje tylko fabryki, a `DataStream` nie zna
  konkretnych klas.

---

## 15. Szybka ściąga — jedno zdanie na pytanie

| Pytanie | Odpowiedź |
|---|---|
| Co to jest ABC? | Klasa, której nie można utworzyć bez implementacji metod abstrakcyjnych. |
| Co to jest Protocol? | Typowanie strukturalne: liczy się kształt, nie dziedziczenie. |
| ABC vs Protocol? | Nominalne vs strukturalne; ABC wymaga dziedziczenia, Protocol nie. |
| Co robi `validate`? | Mówi, czy dane pasują do procesora (bool). |
| Co robi `ingest`? | Przetwarza dane i zapisuje je w kolejce; rzuca przy złych danych. |
| Co robi `output`? | Zwraca i usuwa najstarszy `(rank, value)`. |
| Skąd rank? | Nadawany przy `ingest`, rośnie per procesor. |
| Co to FIFO? | First In, First Out; `pop(0)`. |
| Po co `total`/`remaining`? | Statystyki: przyjęte vs w kolejce. |
| Po co `DataStream`? | Routuje elementy po `validate`; nie zna konkretnych klas. |
| Co to polimorfizm? | Wybór metody konkretnej klasy przez wspólny interfejs w runtime. |
| Po co `Protocol`? | Pluginy bez dziedziczenia; wystarczy `process_output`. |
| Po co `CSVPlugin`/`JSONPlugin`? | Ręczny eksport formatów bez `csv`/`json`. |
| Co robi `output_pipeline`? | Pobiera `nb` z każdego procesora i woła plugin. |
| Po co abstract factory? | Klient dostaje base/evolved, nie zna konkretnych klas. |
| Po co `TransformCapability`? | Zdolność jako osobny kontrakt, nie wymuszona na każdej encji. |
| Co to MRO? | Kolejność szukania metod w wielokrotnym dziedziczeniu. |
| Po co `BattleStrategy`? | Algorytm walki jako obiekt; turniej nie zna rodzin. |
| Co robi `is_valid`? | Mówi, czy encja pasuje do strategii. |
| Co robi `act`? | Wykonuje walkę; rzuca `InvalidStrategyError`, gdy para zła. |
| Gdzie jest `isinstance`? | W `validate`, w `capacitor.py` i w strategiach; nigdy w routingu/turnieju po konkretnej rodzinie. |
| Co z nowym procesorem? | Nowa klasa + rejestracja; `DataStream` bez zmian. |
| Co z nową rodziną? | Nowe encje + fabryka; strategie/turniej bez zmian. |
| Co z nową strategią? | Nowa klasa `BattleStrategy`; turniej bez zmian. |
| Co z nową zdolnością? | Nowa klasa ABC + encje; nowa strategia może ją sprawdzać. |
| Dlaczego mypy ma błąd? | Celowy test `ingest("foo")` z PDF ex0. |
| Dlaczego `bool` nie jest liczbą? | `True`/`False` to wartości logiczne; wykluczone świadomie. |
| Dlaczego pusta lista jest odrzucana? | `all([])` jest True; bez `len` procesor nic by nie zapisał. |
| Dlaczego CSV/JSON ręcznie? | Importy tylko `abc`/`typing`; PDF wymaga manualnego formatu. |
| Czy plugin musi dziedziczyć? | Nie; `Protocol` jest strukturalny. |
| Czy `TransformCapability` to `Creature`? | Nie; to osobna zdolność. |
| Czy `ex3` eksportuje `Flameling`? | Nie; tylko fabryki. |
| Czy turniej prewaliduje? | Nie; `act` waliduje per encja. |

---

Powodzenia. Najważniejsze: nie musisz recytować kodu. Wybierz 3–4
pliki, które naprawdę rozumiesz, i umiej je prześledzić od wejścia do
wyjścia. Reszta to nazwanie wzorców, które już znasz.
