# P05bis — The Codex: kompletny przewodnik po projekcie

> **Źródło wymagań:** `P05bisNew.pdf`. Plik `P05new.pdf` jest duplikatem
> `P03new.pdf` (ten sam SHA-256) i nie dotyczy tego modułu.

## Streszczenie projektu (przeczytaj najpierw)

**The Codex** to projekt o tym, jak Python organizuje kod w większą całość:
środowiska wirtualne, zależności, konfiguracja przez zmienne środowiskowe,
pakiety, `__init__.py`, importy absolutne i względne oraz cykle importów.

Budujesz jedno laboratorium alchemika w pięciu ćwiczeniach:

1. **ex0 — The Sealed Laboratory:** tworzysz i wykrywasz virtual environment,
   deklarujesz zależności w `requirements.txt` i `pyproject.toml`, pokazujesz
   różnicę pip vs Poetry.
2. **ex1 — The Oracle:** konfiguracja przez `.env` i zmienne środowiskowe,
   bez sekretów w kodzie; środowisko ma pierwszeństwo przed `.env`.
3. **ex2 — The Alembic:** `elements.py` na rootcie i pakiet `alchemy/`;
   `__init__.py` wystawia tylko `create_air`, a `create_earth` ma być
   nieosiągalne przez `import alchemy`.
4. **ex3 — Distillation and Transmutation:** `alchemy/potions.py` korzysta
   z czterech żywiołów, a `alchemy/transmutation/recipes.py` łączy import
   absolutny i względny.
5. **ex4 — Avoid the Explosion:** light grimoire działa mimo wzajemnej
   zależności, dark grimoire celowo wybucha cyklem importów.

Efekt końcowy to drzewo plików z PDF-a, które uruchamia się z roota repo,
przechodzi `flake8` i `mypy`, a Ty umiesz wyjaśnić każdy import i każdy
mechanizm, nie tylko „bo tak działa”.

**Czego PDF zabrania:** modyfikowania `sys.path`, używania `eval()`/`exec()`,
wrzucania `lab_env/` i `.env` do repo. **Ex0 i ex1** mogą używać zewnętrznych
bibliotek, bo tego uczą. **Ex2–ex4** mogą importować wyłącznie moduły, które
sam tworzysz.

---

## 1. Co dokładnie oddajesz

Docelowe drzewo z PDF-a:

```text
.
|-- ex0
|   |-- construct.py
|   |-- loading.py
|   |-- pyproject.toml
|   `-- requirements.txt
|-- ex1
|   |-- .env.example
|   |-- .gitignore
|   |-- oracle.py
|   `-- requirements.txt
|-- alchemy
|   |-- __init__.py
|   |-- elements.py
|   |-- potions.py
|   |-- transmutation
|   |   |-- __init__.py
|   |   `-- recipes.py
|   `-- grimoire
|       |-- __init__.py
|       |-- dark_spellbook.py
|       |-- dark_validator.py
|       |-- light_spellbook.py
|       `-- light_validator.py
|-- elements.py
|-- ft_alembic_0.py
|-- ft_alembic_1.py
|-- ft_distillation_0.py
|-- ft_transmutation_0.py
|-- ft_kaboom_0.py
`-- ft_kaboom_1.py
```

Nie oddawaj: `lab_env/`, `.venv/`, `ex1/.env`, sekretów, cache’y.
`poetry.lock` nie jest w drzewie z PDF-a; jeśli go wygenerujesz, sprawdź,
czy nie łamie listy „tylko wymagane pliki”.

---

## 2. Zasady, które decydują o zdaniu

- Python 3.10+.
- `flake8` — zero błędów.
- Wszystkie funkcje i metody mają adnotacje typów; `mypy` ma być czyste
  (poza celowymi błędami opisanymi w PDF-ie).
- Standardowe klasy i kolekcje oraz ich metody są dozwolone.
- Wbudowane funkcje są dozwolone poza `eval()` i `exec()`.
- **Każde ćwiczenie ma własną listę dozwolonych importów.**
- **Nie wolno modyfikować `sys.path`.**
- Ex0/ex1: zewnętrzne biblioteki są częścią zadania.
- Ex2–ex4: tylko moduły, które sam tworzysz; funkcje proste, zwracające
  stringi.
- Nie commituj `.env` ani virtualenv.
- `__init__.py` jest bramą pakietu: to, co w nim zaimportujesz, staje się
  częścią interfejsu; to, czego nie zaimportujesz, nie jest widoczne
  przez `import alchemy`.

---

## 3. Mapa mentalna — co tu naprawdę ćwiczysz

### Virtual environment

`python3 -m venv lab_env` tworzy katalog z własnym interpreterem i własnym
`site-packages`. Po aktywacji `sys.prefix` wskazuje `lab_env`, a
`sys.base_prefix` — interpreter bazowy. To dlatego `construct.py` może
odróżnić „inside” od „outside” bez zaglądania do `sys.path`.

Venv **nie** izoluje: zmiennych środowiskowych, plików w repo, procesów
systemowych ani globalnych danych. Izoluje przede wszystkim interpreter
i miejsce instalacji pakietów.

### pip vs Poetry

- `requirements.txt`: lista nazw/wersji; pip rozwiązuje zależności w
  momencie instalacji.
- `pyproject.toml`: deklaracja projektu i zależności; Poetry rozwiązuje
  graf i (przy `poetry.lock`) pinuje dokładne wersje, żeby instalacja była
  powtarzalna.
- `pyproject.toml` bez locka nadal deklaruje constraints, ale nie gwarantuje
  identycznych wersji u kolegi.

### `.env` i zmienne środowiskowe

`python-dotenv` wczytuje plik `.env` do `os.environ`. Domyślnie
`load_dotenv()` **nie nadpisuje** już istniejących zmiennych — dlatego
`MATRIX_MODE=production python3 ex1/oracle.py` wygrywa z `.env`. Gdybyś dał
`override=True`, `.env` nadpisałby środowisko i złamał wymóg PDF-a.

Sekret w zmiennej środowiskowej nie jest w kodzie, ale nadal może wyciec:
przez logi, procesy potomne, zrzuty pamięci, `.env` na dysku. To jest
odpowiedź na pytanie „co nadal nie jest bezpieczne?”.

### Pakiet i `__init__.py`

Folder z `__init__.py` staje się pakietem. `__init__.py` wykonuje się przy
imporcie pakietu i tworzy jego przestrzeń nazw. Jeśli w środku jest
`from .elements import create_air`, to `alchemy.create_air` istnieje.
Jeśli nie ma `create_earth`, to `alchemy.create_earth` nie istnieje — mimo
że `alchemy/elements.py` tę funkcję definiuje.

Subtelność: po imporcie podmodułu Python ustawia go jako atrybut pakietu,
więc `alchemy.elements.create_earth` może być osiągalne. PDF testuje
`alchemy.create_earth()`, czyli **interfejs top-level**, nie submoduł.

### Import absolutny vs względny

- Absolutny: `from elements import create_fire` — od korzenia projektu.
- Względny: `from .elements import create_air` — wewnątrz pakietu.
- `from ..elements import ...` — o poziom wyżej; nie wychodź ponad top-level.

Absolute są czytelniejsze dla modułów spoza pakietu; relative są odporne
na zmianę nazwy pakietu. PDF wymaga co najmniej jednego z każdego w ex3.

### Cykl importów

Gdy `dark_spellbook` importuje `dark_validator`, a `dark_validator` od razu
importuje `dark_spellbook`, drugi import trafia na **częściowo
zainicjalizowany moduł**. Nazwa, której jeszcze nie ma, daje `ImportError`.
Light grimoire robi to samo, ale nie w czasie importu — np. importuje
validator dopiero w środku funkcji albo korzysta ze wspólnego modułu
stałych. To jest różnica między „działa” a „wybucha”, nie różnica
w nazwach plików.

---

## 4. Kolejność pracy

| Etap | Co robisz | Efekt |
|---|---|---|
| 1 | ex0/construct.py | wykrywanie venv i różny output |
| 2 | ex0/loading.py + requirements + pyproject | import pandas/numpy, wersje, brak crasha |
| 3 | ex1/oracle.py + .env.example + .gitignore | konfiguracja, override, bezpieczeństwo |
| 4 | ex2 elements + alchemy/__init__ + skrypty | import i brama pakietu |
| 5 | ex3 potions + transmutation | importy zagnieżdżone, absolute/relative |
| 6 | ex4 light + dark grimoire | cykl importów: naprawa i celowa awaria |
| 7 | testy, flake8, mypy, drzewo | gotowe do obrony |

Nie zaczynaj od ex4. Najpierw musisz zobaczyć, jak działa `__init__.py`
i importy w ex2/ex3, inaczej cykl będzie magią.

---

## 5. Ex0 — The Sealed Laboratory

### Pliki

`ex0/construct.py`, `ex0/loading.py`, `ex0/requirements.txt`,
`ex0/pyproject.toml`.

### `construct.py` — co ma robić

1. Sprawdzić, czy działa w venv.
2. Pokazać `sys.executable`, nazwę venv, ścieżkę środowiska.
3. Poza venv: ostrzeżenie i instrukcje `python3 -m venv`, `source`.
4. Pokazać różnicę między globalnym a venvowym `site-packages`.

Szkic detekcji:

```python
import os
import site
import sys


def venv_name() -> str | None:
    if sys.prefix != sys.base_prefix:
        return os.path.basename(sys.prefix)
    if os.environ.get("VIRTUAL_ENV"):
        return os.path.basename(os.environ["VIRTUAL_ENV"])
    return None


def site_packages() -> str | None:
    try:
        return site.getsitepackages()[0]
    except AttributeError:
        return None
```

`site` jest w `Authorized` dla ex0 i musi być naprawdę użyte — nie zostawiaj
martwego importu (`flake8` F401). `site.getsitepackages()[0]` daje pierwszą
ścieżkę instalacji pakietów; w venv to zwykle
`lab_env/lib/pythonX.Y/site-packages`. Wyświetl ją w sekcji
„Reagent installation path” tylko wtedy, gdy nie jest `None`.

Dlaczego to działa:

- w venv `sys.prefix` to katalog venv, a `sys.base_prefix` to interpreter
  bazowy; różnica oznacza venv;
- `VIRTUAL_ENV` to dodatkowa wskazówka ustawiana przez aktywację;
- `sys.real_prefix` dotyczy starszych virtualenv; nie jest konieczne, ale
  możesz sprawdzić i wyjaśnić.

**Pułapka Windows:** linia aktywacji z PDF-a to
`lab_env\Scripts\activate`. W kodzie Pythona zapisz ją jako raw string
`r"lab_env\Scripts\activate"` albo podwój backslashe
`"lab_env\\Scripts\\activate"`. Zwykły string `"lab_env\Scripts\activate"`
ma niepoprawną sekwencję `\S`: Python 3.12+ zgłasza `SyntaxWarning`,
a `flake8` — W605. To nie jest kosmetyka, jeśli chcesz pokazać instrukcję
Windows na obronie.

Poza venv output ma mieć sekcję „LABORATORY STATUS: You are working in the
open”, ostrzeżenie i instrukcje. W venv: „The laboratory is sealed”, nazwę,
ścieżkę i `site-packages`. Nie modyfikuj `sys.path`.

### `loading.py` — co ma robić

- Zaimportować `pandas` i `numpy`.
- Pokazać wersje (`pandas.__version__`, `numpy.__version__`).
- Jeśli biblioteki brakuje — złapać `ImportError` i wypisać polecenia
  instalacji dla pip i Poetry, bez crasha.
- Pokazać różnicę pip vs Poetry w outputcie.

Szkic (dynamiczny import przez `importlib`, który jest na liście
`Authorized` dla ex0):

```python
import importlib


def reagent_version(name: str) -> str | None:
    try:
        module = importlib.import_module(name)
    except ImportError:
        return None
    return str(getattr(module, "__version__", "unknown"))
```

W `main` przejdź po `("pandas", "numpy")`: jeśli wersja jest `None`,
wypisz brak i komendy dla pip/Poetry; jeśli nie — wersję. Dynamiczny
import pozwala uniknąć problemu `pandas = None` pod `mypy`, a nadal
„importuje każdy zadeklarowany reagent”. Jeśli wolisz statyczne
`import pandas`, możesz je zostawić w `try/except`, ale wtedy typuj
sentinel świadomie (np. `Any` lub `# type: ignore[assignment]` z
uzasadnieniem).

Wersje pobieraj z zaimportowanego modułu, nie z `pip show` (subprocess
nie jest dozwolony).

### `requirements.txt`

```text
pandas>=2.1
numpy>=1.25
```

### `pyproject.toml` (Poetry)

Minimalny kształt:

```toml
[build-system]
requires = ["poetry-core"]
build-backend = "poetry.core.masonry.api"

[tool.poetry]
name = "sealed-laboratory"
version = "0.1.0"
description = "P05bis ex0"
authors = ["Your Name <you@example.com>"]
package-mode = false

[tool.poetry.dependencies]
python = "^3.10"
pandas = "^2.1"
numpy = "^1.25"
```

`[build-system]` nie jest opcjonalną ozdobą: mówi instalatorowi, że projekt
buduje Poetry, i pozwala `poetry install`/`pip install .` znaleźć backend
`poetry-core`. Bez niego część wersji Poetry ostrzega albo odmawia budowy.
Nie usuwaj tej sekcji tylko dlatego, że `package-mode = false` wyłącza
pakowanie biblioteczne.

`package-mode = false` mówi Poetry, że to nie jest biblioteka do
pakowania, tylko projekt z zależnościami. Jeśli Twoja wersja Poetry tego
nie wspiera, sprawdź `poetry --version` i użyj składni zgodnej z nią;
nie zmieniaj struktury plików.

### Testy

```bash
cd "Python Modules/P05bis"

# poza venv
python3 ex0/construct.py

python3 -m venv lab_env
source lab_env/bin/activate
python3 ex0/construct.py

pip install -r ex0/requirements.txt
python3 ex0/loading.py

# Poetry — z katalogu ex0, bo tam jest pyproject.toml
cd ex0
deactivate          # najpierw wyjdź z lab_env
poetry install      # Poetry stworzy własne środowisko
poetry run python loading.py
cd ..
```

Po testach `deactivate` i nie commituj `lab_env/` ani wygenerowanego
`ex0/poetry.lock` (nie ma go w docelowym drzewie PDF-a). Kolejność ma
znaczenie: jeśli `lab_env` jest aktywne, Poetry może użyć tego środowiska
zamiast stworzyć własne i wtedy „test Poetry” nie sprawdza tego, co
myślisz. `poetry install` uruchamiaj więc po `deactivate`, a
`poetry env info` pozwala sprawdzić, którego interpretera faktycznie użył.

### Pułapki ex0

- `sys.prefix` sam nie wystarczy, jeśli nie porównasz go z `base_prefix`.
- Nie używaj `sys.path.append` — zakaz.
- `loading.py` nie może się wywalić, gdy `pandas` nie ma.
- Poetry uruchamiaj tam, gdzie leży `pyproject.toml`; inaczej „project not
  found”.
- Nie wpisuj wersji na sztywno w kodzie; czytaj z modułu.

---

## 6. Ex1 — The Oracle

### Pliki

`ex1/oracle.py`, `ex1/requirements.txt`, `ex1/.env.example`,
`ex1/.gitignore`.

### Konfiguracja

Zmienne:

- `MATRIX_MODE` — `development` / `production`;
- `DATABASE_URL`;
- `API_KEY`;
- `LOG_LEVEL`;
- `ZION_ENDPOINT`.

### `oracle.py` — mechanizm

```python
import os

from dotenv import load_dotenv

env_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), ".env"
)
load_dotenv(env_path)  # override=False: środowisko wygrywa z .env
```

Ścieżka jest liczona od `__file__`, nie od bieżącego katalogu. Dzięki temu
`python3 ex1/oracle.py` z roota i `cd ex1 && python3 oracle.py` czytają ten
sam `ex1/.env`. Samo `load_dotenv()` opiera się na heurystyce wyszukiwania
pliku, a wymaganie PDF-a mówi konkretnie o `ex1/.env`; jawne `__file__`
usuwa tę niejasność. Nie zmieniaj `cwd` ani `sys.path`, żeby to naprawić.

Potem `os.getenv` z defaultami. `load_dotenv()` wczytuje `.env`, ale nie
nadpisuje istniejących zmiennych. Dzięki temu:

```bash
MATRIX_MODE=production API_KEY=secret123 python3 ex1/oracle.py
```

ma pierwszeństwo przed `.env`. Gdybyś użył `override=True`, `.env` wygrałby
i złamał wymóg PDF-a.

Output ma pokazać tryb, bazę, dostęp API (bez wypisywania sekretu), log
level, endpoint oraz „Configuration security check”. W produkcji zmień
zachowanie outputu (np. inne komunikaty, wymagany API key); nie crashuj
przy brakach.

### `.env.example` i `.gitignore`

`.env.example`:

```text
MATRIX_MODE=development
DATABASE_URL=postgresql://localhost/dev
API_KEY=change-me
LOG_LEVEL=DEBUG
ZION_ENDPOINT=https://zion.local
```

`.gitignore` musi zawierać `.env`. Nie commituj prawdziwego `.env`.
Możesz też dodać `__pycache__/`, `*.pyc`, `.venv/`.

### Bezpieczeństwo

- Nie wypisuj `API_KEY` w całości; pokaż „Authenticated” albo maskę.
- `.env` jest w `.gitignore`; `.env.example` nie zawiera sekretów.
- Sprawdzanie „.env properly ignored” może polegać na odczytaniu
  `.gitignore` i sprawdzeniu wpisu; nie używaj `subprocess`/`git` w kodzie.
- Pamiętaj: zmienna środowiskowa nie jest „bezpieczna” sama w sobie;
  jest lepsza niż stała w kodzie, ale może wyciec przez logi/procesy.

### Testy

```bash
cd "Python Modules/P05bis"
cp ex1/.env.example ex1/.env
python3 ex1/oracle.py

MATRIX_MODE=production API_KEY=secret123 python3 ex1/oracle.py
python3 ex1/oracle.py  # bez .env: defaulty + ostrzeżenie
```

### Pułapki ex1

- `load_dotenv(override=True)` — zły kierunek priorytetów.
- Brak `.env` nie może crashować.
- Nie commituj `.env`; nie wypisuj sekretów.
- `python-dotenv` musi być w `requirements.txt`.
- `.gitignore` dotyczy `ex1/.env`, nie tylko roota.
- `mypy ex1/oracle.py` uruchamiaj w środowisku, w którym naprawdę jest
  `python-dotenv` (np. po `poetry install` albo `pip install python-dotenv`).
  Inaczej `mypy` zgłosi `Cannot find implementation or library stub for
  module named "dotenv"`, choć kod działa. To błąd środowiska, nie importu.

---

## 7. Ex2 — The Alembic

### Pliki

`elements.py` (root), `alchemy/__init__.py`, `alchemy/elements.py`,
`ft_alembic_0.py`, `ft_alembic_1.py`.

### Architektura

- `elements.py`: `create_fire() -> str`, `create_water() -> str`.
- `alchemy/elements.py`: `create_earth() -> str`, `create_air() -> str`.
- `alchemy/__init__.py`: wystawia `create_air` i **nic więcej** z funkcji
  create_*.

```python
# alchemy/__init__.py
from .elements import create_air

__all__ = ["create_air"]
```

`__all__` pomaga też `flake8`owi nie zgłaszać F401 dla importu, który
istnieje po to, by go re-eksportować.

### `ft_alembic_0.py`

```python
import elements

print("=== Alembic 0 ===")
print("Using: 'import ...' structure to access elements.py")
print(f"Testing create_fire: {elements.create_fire()}")
```

To jest import absolutny z roota. Uruchamiaj z roota repo, żeby root był
w `sys.path` bez jego modyfikowania.

### `ft_alembic_1.py`

```python
import alchemy

print("=== Alembic 1 ===")
print("Accessing the alchemy module using 'import alchemy'")
print(f"Testing create_air: {alchemy.create_air()}")
print("Now show that not all functions can be reached")
print("This will raise an exception!")
print("Testing the hidden create_earth: ", end="")
print(f"{alchemy.create_earth()}")
```

Pierwszy z dwóch ostatnich printów nie dodaje `\n`, więc prefiks
`Testing the hidden create_earth: ` zostaje w buforze i traceback pojawia
się po nim w tej samej linii — dokładnie jak w PDF-ie. Gdybyś napisał
`print(f"Testing the hidden create_earth: {alchemy.create_earth()}")`,
Python najpierw wywołałby `create_earth()` (bo argument f-stringa jest
obliczany przed `print`), a prefiks w ogóle by się nie wypisał.

Ostatnie wywołanie ma rzucić `AttributeError`. `mypy` zgłosi błąd
`attr-defined` — to jest oczekiwane. Nie „naprawiaj” tego przez dodanie
`create_earth` do `__init__.py`.

Dlaczego `alchemy.create_earth` nie istnieje: `__init__.py` zaimportował
tylko `create_air`. `create_earth` jest funkcją w podmodule, ale nie jest
przypisana do przestrzeni nazw pakietu. `import alchemy` nie importuje
wszystkich funkcji z podmodułów automatycznie.

### Testy

```bash
cd "Python Modules/P05bis"
python3 ft_alembic_0.py
python3 ft_alembic_1.py   # oczekiwany traceback AttributeError
```

### Pułapki ex2

- Nie dodawaj `create_earth` do `__init__.py`; to psuje cały sens.
- `from alchemy import *` może ujawnić tylko `__all__`; nie testuj tym.
- `alchemy.elements.create_earth` może być osiągalne po imporcie
  podmodułu — PDF testuje `alchemy.create_earth`, nie submoduł.
- `flake8` F401 w `__init__.py`: użyj `__all__` i wyjaśnij re-eksport.
- `mypy` błąd jest celowy; nie dodawaj `# type: ignore` bez wyjaśnienia.

---

## 8. Ex3 — Distillation and Transmutation

### Pliki

`alchemy/potions.py`, `alchemy/transmutation/__init__.py`,
`alchemy/transmutation/recipes.py`, `ft_distillation_0.py`,
`ft_transmutation_0.py`.

### `potions.py` — cztery żywioły

Dwa żywioły są poza pakietem (`elements.py` na rootcie), dwa w
`alchemy/elements.py`. Połączenie:

```python
from elements import create_fire, create_water
from .elements import create_air, create_earth


def healing_potion() -> str:
    return (
        "Healing potion brewed with "
        f"'{create_earth()}' and '{create_air()}'"
    )


def strength_potion() -> str:
    return (
        "Strength potion brewed with "
        f"'{create_fire()}' and '{create_water()}'"
    )
```

`from elements` to import absolutny z roota; `from .elements` to względny
w pakiecie. Nie modyfikuj `sys.path`.

### `ft_distillation_0.py`

```python
from alchemy.potions import healing_potion, strength_potion

print("=== Distillation 0 ===")
print("Direct access to alchemy/potions.py")
print(f"Testing strength_potion: {strength_potion()}")
print(f"Testing healing_potion: {healing_potion()}")
```

Oczekiwany output:

```text
Strength potion brewed with 'Fire element created' and 'Water element created'
Healing potion brewed with 'Earth element created' and 'Air element created'
```

### `transmutation/recipes.py`

Wymagania: `lead_to_gold()` oraz **co najmniej jeden import absolutny i
jeden względny**. Przykład:

```python
from elements import create_fire          # absolute
from ..elements import create_air         # relative
from ..potions import strength_potion    # relative


def lead_to_gold() -> str:
    return (
        "Recipe transmuting Lead to Gold: brew "
        f"'{create_air()}' and '{strength_potion()}' "
        f"mixed with '{create_fire()}'"
    )
```

`alchemy/transmutation/__init__.py` musi istnieć; może być pusty albo
re-eksportować `lead_to_gold`.

### `ft_transmutation_0.py`

```python
import alchemy.transmutation.recipes as recipes

print("=== Transmutation 0 ===")
print("Using file alchemy/transmutation/recipes.py directly")
print(f"Testing lead to gold: {recipes.lead_to_gold()}")
```

Oczekiwany output zawiera zagnieżdżone cudzysłowy:

```text
Recipe transmuting Lead to Gold: brew 'Air element created' and 'Strength potion brewed with 'Fire element created' and 'Water element created'' mixed with 'Fire element created'
```

To nie jest błąd — tak wygląda string z PDF-a. Uważaj na f-stringi i
apostrofy; nie zmieniaj cudzysłowów „na ładniejsze”.

### Pułapki ex3

- `from elements` działa tylko wtedy, gdy root jest w `sys.path`; nie
  dodawaj go ręcznie — uruchamiaj z roota.
- `from ..elements` wychodzi z `transmutation` do `alchemy`; nie próbuj
  `...`.
- `alchemy/transmutation/__init__.py` jest wymagany.
- Funkcje mają zwracać stringi, nie printować w środku.
- Nie importuj zewnętrznych bibliotek w ex2–ex4.

---

## 9. Ex4 — Avoid the Explosion

### Pliki

`alchemy/grimoire/__init__.py`, `light_spellbook.py`, `light_validator.py`,
`dark_spellbook.py`, `dark_validator.py`, `ft_kaboom_0.py`,
`ft_kaboom_1.py`.

### Light grimoire — jak uniknąć cyklu

Wymagane funkcje:

- `light_spell_allowed_ingredients() -> list[str]` — `["earth", "air",
  "fire", "water"]`.
- `validate_ingredients(ingredients: str) -> str` — zwraca string z
  składnikami i `VALID`/`INVALID`; ważne, jeśli zawiera co najmniej jeden
  dozwolony składnik, case-insensitive.
- `light_spell_record(spell_name: str, ingredients: str) -> str` — decyduje
  na podstawie walidatora.

Problem: spellbook potrzebuje walidatora, walidator potrzebuje listy z
spellbooka. Rozwiązania:

**A. Lazy import w walidatorze (najmniejsza zmiana):**

```python
# light_validator.py
def validate_ingredients(ingredients: str) -> str:
    from .light_spellbook import light_spell_allowed_ingredients

    allowed = light_spell_allowed_ingredients()
    text = ingredients.lower()
    valid = any(item in text for item in allowed)
    return f"{ingredients} - {'VALID' if valid else 'INVALID'}"
```

W czasie importu nie ma cyklu; import jest wykonywany dopiero przy
wywołaniu, gdy `light_spellbook` jest już gotowy.

**B. Wspólny moduł stałych** (np. `grimoire/ingredients.py`): oba pliki
importują listę z trzeciego modułu; brak cyklu, jedno źródło prawdy, ale
jeden plik więcej do wytłumaczenia.

**C. Walidator jako właściciel listy**, a spellbook tylko deleguje — też
brak cyklu, ale semantycznie odwraca role.

Na obronie powiedz, dlaczego wybrałeś dane rozwiązanie i jakie ma
ograniczenia. Nie wystarczy „bo działa”.

### `light_spell_record` — dokładny format

Przykład z PDF-a:

```text
Spell recorded: Fantasy (Earth, wind and fire - VALID)
```

Czyli walidator zwraca `"Earth, wind and fire - VALID"`, a spellbook
składa `f"Spell recorded: {spell_name} ({validation})"`. Dla invalid
użyj np. `"Spell rejected: ... (INVALID)"`; sprawdź, czy output jest
spójny.

Uwaga na pułapkę: `"INVALID".endswith("VALID")` zwraca `True`! Nie
sprawdzaj więc `validation.endswith("VALID")`; używaj
`validation.endswith(" - VALID")` albo porównania dokładnego.

### `alchemy/grimoire/__init__.py`

Może wystawiać funkcję light, np.:

```python
from .light_spellbook import light_spell_record

__all__ = ["light_spell_record"]
```

Nie importuj tam dark_spellbook — `import alchemy.grimoire` nie może
wybuchać.

### Dark grimoire — celowa awaria

`dark_spellbook.py` i `dark_validator.py` mają mieć **top-level** wzajemne
importy:

```python
# dark_spellbook.py
from .dark_validator import dark_validate_ingredients
```

```python
# dark_validator.py
from .dark_spellbook import dark_spell_allowed_ingredients
```

**Rozbieżność w PDF-ie:** tekst (str. 20) mówi „with dark_-prefixed
function names”, ale przykładowy traceback (str. 21) importuje
`from .dark_validator import validate_ingredients`, bez prefiksu. Nie da się
spełnić obu wersji jednocześnie. Wybierz jedną i bądź konsekwentny:

- **wariant A (zgodny z tekstem):** `dark_validate_ingredients` i
  `dark_spell_allowed_ingredients` — mocniejszy kontrakt nazw;
- **wariant B (zgodny z tracebackiem):** `validate_ingredients` i
  `dark_spell_allowed_ingredients` — odtworzysz dosłownie komunikat
  `cannot import name ...` z PDF-a.

W obu wariantach import w drugim pliku musi wskazywać nazwę, która
faktycznie istnieje w pierwszym; inaczej dostaniesz `ImportError` o złej
nazwie, a nie o cyklu. Na obronie powiedz wprost, że przykład w PDF-ie jest
niespójny i dlaczego wybrałeś swój wariant.

`ft_kaboom_1.py` ma najpierw wypisać nagłówek, a potem zaimportować
`dark_spellbook` i wywołać zapis. Import musi rzucić `ImportError`:
`cannot import name ... from partially initialized module ... (most likely
due to a circular import)`.

Jeśli wstawisz import na samą górę `ft_kaboom_1.py`, zobaczysz traceback
przed nagłówkiem; jeśli wstawisz go na poziomie modułu *po* `print(...)`,
`flake8` zgłosi `E402` (*module level import not at top of file*). Najczystsze
rozwiązanie: wypisz nagłówek i wykonaj `from alchemy.grimoire.dark_spellbook
import ...` **wewnątrz funkcji** (np. `main()`), wtedy output zgadza się z
PDF-em i `flake8` milczy. Nie łap wyjątku, jeśli chcesz odtworzyć przykład;
PDF pozwala złapać, ale „must fail and raise” jest ważniejsze niż ładny output.

### Testy

```bash
cd "Python Modules/P05bis"
python3 ft_kaboom_0.py
python3 ft_kaboom_1.py   # oczekiwany ImportError
```

### Pułapki ex4

- Light nie może mieć top-level cyklu; dark musi go mieć.
- `import alchemy.grimoire` nie może importować dark.
- Nie kopiuj light i nie zmieniaj nazw — dark ma być świadomie inny.
- `INVALID` kończy się na `VALID`; nie używaj `endswith("VALID")`.
- Dark ma failować; nie „naprawiaj” go.
- `with`/pliki nie są tu potrzebne; to projekt importów.

---

## 10. Testy całego projektu

```bash
cd "Python Modules/P05bis"

flake8 --max-line-length=79 ex0 ex1 alchemy elements.py ft_*.py
mypy ex0 ex1 alchemy elements.py ft_*.py
mypy --strict ex0 ex1 alchemy elements.py ft_*.py

python3 ex0/construct.py
python3 ex0/loading.py

cp ex1/.env.example ex1/.env
python3 ex1/oracle.py
MATRIX_MODE=production API_KEY=secret123 python3 ex1/oracle.py

python3 ft_alembic_0.py
python3 ft_alembic_1.py          # AttributeError, celowo
python3 ft_distillation_0.py
python3 ft_transmutation_0.py
python3 ft_kaboom_0.py
python3 ft_kaboom_1.py           # ImportError, celowo
```

Dla `flake8`/`mypy` uruchamianych z roota: jeśli `mypy` nie widzi
pakietów, sprawdź, czy masz `__init__.py` w `alchemy/` i
`alchemy/transmutation/` oraz czy uruchamiasz z roota. Nie dodawaj
`sys.path` do kodu.

---

## 11. Pytania na obronę

| Pytanie | Odpowiedź |
|---|---|
| Co izoluje venv? | Interpreter i `site-packages`; nie izoluje env vars, plików, procesów ani globalnych danych. |
| Po co `sys.base_prefix`? | Żeby odróżnić interpreter bazowy od venv; `sys.prefix != base_prefix` oznacza venv. |
| pip vs Poetry? | pip + requirements rozwiązuje przy instalacji; Poetry rozwiązuje graf i lockuje wersje, więc install jest powtarzalny. |
| Co daje `pyproject.toml` bez locka? | Deklarację constraints i metadanych; nie gwarantuje identycznych wersji jak lock. |
| Dlaczego `.env` nie może być w repo? | Zawiera sekrety; `.gitignore` ma `.env`, a `.env.example` pokazuje tylko placeholdery. |
| Dlaczego środowisko wygrywa z `.env`? | `load_dotenv()` domyślnie nie nadpisuje istniejących zmiennych; `override=True` odwróciłby priorytet. |
| Co nadal może wyciec? | Sekret może trafić do logów, procesów potomnych, zrzutów pamięci, `.env` na dysku. |
| Co robi `__init__.py`? | Wykonuje się przy imporcie pakietu i tworzy jego interfejs; tylko zaimportowane nazwy są top-level. |
| Dlaczego `alchemy.create_earth` nie działa? | Bo `__init__.py` nie zaimportował tej nazwy; submoduł może ją mieć, ale pakiet jej nie wystawia. |
| Absolute vs relative import? | Absolutny od roota, czytelny; względny wewnątrz pakietu, odporny na zmianę nazwy pakietu. |
| Kiedy relative nie zadziała? | Gdy moduł jest uruchamiany jako top-level, a nie importowany; relative wymaga kontekstu pakietu. |
| Czym jest circular import? | Dwa moduły importują się wzajemnie w czasie importu; drugi widzi częściowo zainicjalizowany moduł. |
| Dlaczego dark wybucha, a light nie? | Dark importuje drugi moduł na top-level; light odkłada import do wywołania albo używa wspólnego modułu. |
| Po co `__all__`? | Określa publiczny interfejs przy `from package import *` i pomaga linterom przy re-eksporcie. |
| Dlaczego nie wolno ruszać `sys.path`? | Bo maskuje problemy importowe; projekt ma działać dzięki strukturze pakietu i uruchamianiu z roota. |
| Po co `pyproject.toml` `package-mode=false`? | Bo ex0 to projekt aplikacyjny, nie biblioteka do pakowania; Poetry nie wymaga wtedy package layout. |
| Jak wykryć brak pandas bez crasha? | `try/except ImportError`, sentinel `None`, komunikat z komendami pip/Poetry. |
| Po co `python-dotenv`? | Wczytuje `.env` do `os.environ`; nie jest parserem sekretów ani magazynem bezpieczeństwa. |
| Dlaczego `mypy` zgłasza `alchemy.create_earth`? | Bo atrybut nie istnieje w statycznym typie pakietu; to celowy dowód, że `__init__` go nie wystawia. |
| Co pokazać na żywo? | Nowy venv, zmianę `__init__`, dodanie importu, zepsucie/naprawę cyklu; patrz live taski niżej. |

### Live taski

1. Utwórz świeży venv i pokaż, że `construct.py` zmienia output.
2. Dodaj nowy reagent do requirements i pyproject; pokaż instalację.
3. Ustaw `MATRIX_MODE=production` i pokaż, że środowisko wygrywa z `.env`.
4. Dodaj `create_earth` z `alchemy/elements.py` do `alchemy/__init__.py`;
   pokaż, że wcześniej ukryta funkcja staje się dostępna przez
   `import alchemy`. Nie myl jej z `create_water`, które siedzi w rootowym
   `elements.py`, a nie w pakiecie `alchemy`.
5. Usuń `create_air` z `__init__.py`; pokaż `AttributeError`.
6. Zmień jeden import w `recipes.py` z relative na absolute; pokaż, że
   działa.
7. Napraw light grimoire przez lazy import; zepsuj dark przez top-level
   import i pokaż `ImportError`.

---

## 12. Checklista końcowa

- [ ] drzewo plików dokładnie jak w PDF;
- [ ] `lab_env/` i `.env` nie są w repo;
- [ ] `construct.py` działa przed i po aktywacji venv;
- [ ] `loading.py` nie crashuje bez pandas/numpy;
- [ ] `requirements.txt` i `pyproject.toml` deklarują te same biblioteki;
- [ ] `oracle.py` preferuje env nad `.env`;
- [ ] `.env.example` bez sekretów, `.gitignore` zawiera `.env`;
- [ ] `alchemy.create_air` działa, `alchemy.create_earth` nie;
- [ ] `potions.py` używa czterech żywiołów;
- [ ] `recipes.py` ma absolute i relative import;
- [ ] light grimoire działa bez cyklu;
- [ ] dark grimoire wybucha `ImportError`;
- [ ] `flake8 ex0 ex1 alchemy elements.py ft_*.py`, `mypy ...`,
      `mypy --strict ...` — czyste lub tylko celowe błędy opisane w PDF;
- [ ] umiesz wyjaśnić każdy import i każdy błąd.

---

## 13. Pytania z niebieskich ramek PDF-a

### 1. „What does a virtual environment actually isolate, and what does it not isolate? And why would you ever choose Poetry over a plain requirements.txt?”

**Odpowiedź:** venv izoluje interpreter i `site-packages`; nie izoluje
zmiennych środowiskowych, plików, procesów, bibliotek systemowych ani
sieci. Poetry wybierasz dla deklaracji zależności, resolvera i locka
(`poetry.lock`), który daje powtarzalne wersje; `requirements.txt` jest
prostszy, ale bez pinów/locka mniej powtarzalny.

### 2. „Why is an environment variable a better place for a secret than a constant in your source code? What is still not safe about it?”

**Odpowiedź:** nie trafia do repo ani obrazu, można zmieniać per
środowisko. Nie jest bezpiecznym magazynem: może wyciec przez logi, child
processes, `/proc`, zrzuty pamięci, CI, historię shella albo `.env` na
dysku. W produkcji używa się secret managera, least privilege i rotacji.

### 3. „alchemy/elements.py defines create_earth, yet ft_alembic_1.py cannot reach it through import alchemy. Nothing was hidden, nothing was made private. So what exactly did __init__.py change?”

**Odpowiedź:** `__init__.py` przy imporcie pakietu wykonał
`from .elements import create_air` i związał `create_air` w przestrzeni nazw
`alchemy`. Nie ukrył ani nie sprywatyzował `create_earth`; funkcja nadal
jest w `alchemy.elements`. Zmienił tylko **publiczny interfejs top-level
pakietu**: `alchemy.create_air` istnieje, `alchemy.create_earth` nie.

### 4. „When should an alchemist use an absolute pathway, and when a relative one?”

**Odpowiedź:** absolute (`from elements import ...`, `import alchemy.elements`)
startuje od top-level nazwy w `sys.path`; używaj go do bibliotek, stdlib,
rootowych modułów, skryptów wejściowych i importów między pakietami.
Relative (`from .elements import ...`, `from ..potions import ...`) startuje
od bieżącego pakietu; nadaje się do wnętrza pakietu, nie wyjdzie ponad
top-level i jest odporny na zmianę nazwy pakietu. PEP 8 ogólnie preferuje
absolute; relative to narzędzie, nie obowiązek.

### 5. „Both grimoires describe two files that need each other. Why does only one of them explode?”

**Odpowiedź:** light ma import `light_spellbook` **wewnątrz funkcji**
(lazy import), więc przy imporcie modułów nie ma cyklu; gdy funkcja jest
wywoływana, oba moduły są już gotowe. Dark ma importy na górze: drugi moduł
widzi pierwszy jako częściowo zainicjalizowany i brakuje mu nazwy →
`ImportError`. Różnica to **moment importu**, nie nazwy plików.

---

## 14. Dodatkowe pytania (importy i cykle)

- **Dlaczego `import elements` wewnątrz `alchemy` daje rootowy plik?**
  Bo absolute szuka top-level `elements` w `sys.path`; `alchemy/elements.py`
  to `alchemy.elements`, nie `elements`.
- **Dlaczego `from alchemy import create_earth` nie działa?** Bo
  `__init__.py` nie związał tej nazwy w `alchemy`; `create_earth` jest w
  podmodule.
- **Czy `__all__` ukrywa `create_earth`?** Nie; `__all__` wpływa na
  `from alchemy import *`, nie na `alchemy.elements.create_earth`.
- **Dlaczego `from alchemy import elements` to nie root?** To import
  podmodułu `alchemy.elements`, nie rootowego `elements.py`.
- **Co się stanie, gdy dodasz `create_earth` do `__init__.py`?**
  `alchemy.create_earth()` zacznie działać, ale zmienisz interfejs pakietu;
  w ex2 celowo tak nie robisz.
- **Dlaczego `ft_alembic_1.py` nie może złapać wyjątku?** PDF pozwala go
  złapać, ale przykład pokazuje uncaught `AttributeError`; jeśli łapiesz,
  output zmienia się i trzeba to uzasadnić.

---

## 15. Ewaluacja / co pokazać na żywo

1. `construct.py` przed i po `source lab_env/bin/activate`.
2. `loading.py` z brakującym `pandas`/`numpy` — komunikat, nie crash.
3. `oracle.py` bez `.env`, z `.env` i z `MATRIX_MODE=production`.
4. `import alchemy` → `create_air` działa, `create_earth` nie; potem
   `alchemy.elements.create_earth()` działa.
5. Dodaj/usuń `create_air` w `__init__.py` i pokaż `AttributeError`.
6. `ft_transmutation_0.py` — absolute root + relative package.
7. Light grimoire działa; dark wybucha `ImportError` z powodu cyklu.
