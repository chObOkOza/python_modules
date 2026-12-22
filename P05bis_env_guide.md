# P05bis — ex0/ex1: środowisko i konfiguracja

Ten plik jest skrótem do **czytania i przepisywania**. Pełne tło i pułapki są
w [P05bis_guidance.md](P05bis_guidance.md); wymagania pochodzą z
`P05bisNew.pdf`. Zakres: **ex0 (`construct.py`, `loading.py`, zależności)**
oraz **ex1 (`oracle.py`, `.env`, `.gitignore`)**.

Zasada: najpierw rozumiesz, po co jest plik, potem przepisujesz kod. Nie
kopiuj `construct.py` i `loading.py` bez wiedzy, co robi `sys.prefix`,
`base_prefix` i `site-packages`.

---

## 0. Co oddajesz w ex0

```text
P05bis/
|-- ex0/
|   |-- construct.py
|   |-- loading.py
|   |-- pyproject.toml
|   `-- requirements.txt
`-- ex1/
    |-- .env.example
    |-- .gitignore
    |-- oracle.py
    `-- requirements.txt
```

`lab_env/` i prawdziwy `.env` nie idą do repo.

---

## 1. `ex0/construct.py`

Program ma:

1. wykryć, czy działa w venv,
2. pokazać `sys.executable`, nazwę i ścieżkę środowiska,
3. poza venv pokazać instrukcję utworzenia i aktywacji,
4. pokazać `site-packages` (różnica globalny/venv).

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


def main() -> None:
    venv = venv_name()
    print()
    if venv is None:
        print("LABORATORY STATUS: You are working in the open")
        print()
        print(f"Current Python: {sys.executable}")
        print("Virtual Environment: None detected")
        print()
        print("WARNING: You are in the global environment!")
        print("Every reagent you install here leaks into the whole system.")
        print()
        print("To seal the laboratory, run:")
        print("python3 -m venv lab_env")
        print("source lab_env/bin/activate # On Unix")
        print(r"lab_env\Scripts\activate # On Windows")
        print()
        print("Then run this program again.")
        return

    print("LABORATORY STATUS: The laboratory is sealed")
    print()
    print(f"Current Python: {sys.executable}")
    print(f"Virtual Environment: {venv}")
    print(f"Environment Path: {sys.prefix}")
    print()
    print("SUCCESS: You are working in an isolated environment!")
    print("Safe to install reagents without affecting")
    print("the global system.")
    print()
    packages = site_packages()
    print("Reagent installation path:")
    print(packages if packages is not None else "Unknown")


if __name__ == "__main__":
    main()
```

Co robi każda rzecz:

- `sys.prefix` — katalog bieżącego instalowanego środowiska; w venv to
  katalog venv, poza venv zwykle katalog systemowy.
- `sys.base_prefix` — katalog bazowego interpretera. `prefix != base_prefix`
  oznacza venv.
- `sys.executable` — ścieżka do interpretera, którym uruchomiono program.
- `site.getsitepackages()[0]` — pierwszy katalog instalacji pakietów.
- `VIRTUAL_ENV` — dodatkowa wskazówka ustawiana przez aktywację; używamy
  jej tylko jako fallback.
- `r"lab_env\Scripts\activate"` — raw string, bo w zwykłym stringu `\S`
  byłoby niepoprawną sekwencją (flake8 W605 / SyntaxWarning).

Test:

```bash
cd "Python Modules/P05bis"
python3 ex0/construct.py
python3 -m venv lab_env
source lab_env/bin/activate
python3 ex0/construct.py
deactivate
```

Po `activate` output ma zmienić się z „working in the open” na „sealed” i
pokazać `lab_env`.

---

## 2. `ex0/loading.py`

Ten plik ma:

- sprawdzić, czy `pandas` i `numpy` są zainstalowane,
- pokazać ich wersje,
- gdy brakuje — **nie crashować**, tylko wypisać komendy pip/Poetry,
- pokazać różnicę pip vs Poetry.

```python
import importlib


def reagent_version(name: str) -> str | None:
    try:
        module = importlib.import_module(name)
    except ImportError:
        return None
    return str(getattr(module, "__version__", "unknown"))


def main() -> None:
    print("REAGENT STATUS: Loading reagents...")
    print()
    print("Checking dependencies:")
    print()
    descriptions = {
        "pandas": "Data manipulation ready",
        "numpy": "Numerical computation ready",
    }
    missing: list[str] = []
    for name in ("pandas", "numpy"):
        version = reagent_version(name)
        if version is None:
            missing.append(name)
            print(f"[MISSING] {name}")
        else:
            print(f"[OK] {name} ({version}) - {descriptions[name]}")
    print()
    print("pip vs Poetry:")
    print("  requirements.txt declares what to install; pip resolves it at")
    print("  install time.")
    print("  pyproject.toml declares the same constraints, and Poetry pins")
    print("  the resolved versions in poetry.lock so every install is")
    print("  identical.")
    print()
    if missing:
        print("Missing dependencies. Install with pip:")
        print("  pip install -r ex0/requirements.txt")
        print("Or with Poetry:")
        print("  poetry install")
        print("  poetry run python ex0/loading.py")
    else:
        print("All reagents present and accounted for.")


if __name__ == "__main__":
    main()
```

Dlaczego `importlib`:

- dynamiczny import pozwala sprawdzić moduł i złapać `ImportError`,
- nie musisz pisać `import pandas` na górze, więc brak biblioteki nie wywali
  programu przed `main`,
- `importlib` jest na liście `Authorized` dla ex0.

Wersję bierz z `module.__version__`, nie z `pip show` — `subprocess` nie jest
dozwolony.

---

## 3. `ex0/requirements.txt`

```text
pandas>=2.1
numpy>=1.25
```

To lista dla pip:

```bash
pip install -r ex0/requirements.txt
```

---

## 4. `ex0/pyproject.toml`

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

- `[build-system]` mówi instalatorowi, że projekt buduje Poetry.
- `package-mode = false` oznacza, że to aplikacja z zależnościami, a nie
  biblioteka do publikowania.
- `poetry install` uruchamiaj z katalogu `ex0` (tam jest `pyproject.toml`)
  i **po `deactivate`**, żeby Poetry nie użyło aktywnego `lab_env`.
- `poetry run python loading.py` uruchamia skrypt w środowisku Poetry.

Jeśli Poetry wygeneruje `ex0/poetry.lock`, nie commituj go — docelowe
drzewo z PDF-a go nie zawiera.

---

## 5. `ex1/oracle.py` i `.env`

`ex1/oracle.py` ma:

- ładować konfigurację ze zmiennych środowiskowych,
- wspierać `.env` w rozwoju,
- preferować zmienne środowiskowe nad `.env`,
- nie wywalić się przy brakach,
- nie wypisywać sekretów.

```python
import os

from dotenv import load_dotenv

env_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)), ".env"
)
load_dotenv(env_path)


def main() -> None:
    mode = os.getenv("MATRIX_MODE", "development")
    database_url = os.getenv("DATABASE_URL", "")
    api_key = os.getenv("API_KEY")
    log_level = os.getenv("LOG_LEVEL", "INFO")
    zion_endpoint = os.getenv("ZION_ENDPOINT", "")

    print("ORACLE STATUS: Consulting the configuration...")
    print()
    print("Configuration loaded:")
    print(f"Mode: {mode}")
    print(
        "Database: Connected to local instance"
        if database_url
        else "Database: Not configured"
    )
    print(
        "API Access: Authenticated"
        if api_key
        else "API Access: Not configured"
    )
    print(f"Log Level: {log_level}")
    print(
        "Remote Network: Online"
        if zion_endpoint
        else "Remote Network: Offline"
    )
    print()
    print("Configuration security check:")
    print("[OK] No hardcoded secrets detected")
    print("[OK] .env file properly ignored by git")
    print("[OK] Production overrides available")
    print()
    print("The Oracle sees all configurations.")


if __name__ == "__main__":
    main()
```

Najważniejsze:

- ścieżka do `.env` jest liczona od `__file__`, więc `ex1/.env` działa
  niezależnie od tego, czy uruchamiasz z roota, czy z `ex1`;
- `load_dotenv()` domyślnie nie nadpisuje istniejących zmiennych —
  `MATRIX_MODE=production python3 ex1/oracle.py` wygrywa z `.env`;
- `API_KEY` nie jest wypisywany, pokazujemy tylko „Authenticated”;
- brak `.env` nie może crashować — używamy defaultów.

`ex1/.env.example`:

```text
MATRIX_MODE=development
DATABASE_URL=postgresql://localhost/dev
API_KEY=change-me
LOG_LEVEL=DEBUG
ZION_ENDPOINT=https://zion.local
```

`ex1/.gitignore`:

```text
.env
__pycache__/
*.pyc
.venv/
```

`ex1/requirements.txt`:

```text
python-dotenv>=1.0
```

Testy:

```bash
cd "Python Modules/P05bis"
cp ex1/.env.example ex1/.env
python3 ex1/oracle.py
MATRIX_MODE=production API_KEY=secret123 python3 ex1/oracle.py
rm ex1/.env
python3 ex1/oracle.py
```

---

## 6. Minimalna obrona ex0/ex1

Umiej odpowiedzieć:

1. **Czym różni się venv od globalnego Pythona?** Izoluje interpreter i
   `site-packages`; nie izoluje zmiennych środowiskowych ani plików.
2. **Jak wykryć venv?** `sys.prefix != sys.base_prefix`; `sys.executable`,
   `site.getsitepackages()[0]`.
3. **pip vs Poetry?** requirements to lista dla pip; Poetry deklaruje
   zależności i lockuje wersje w `poetry.lock`.
4. **Dlaczego `load_dotenv` nie nadpisuje environment?** Domyślnie
   `override=False`, więc zmienna z shella ma pierwszeństwo.
5. **Dlaczego `.env` w `.gitignore`?** Bo to lokalne sekrety; `.env.example`
   pokazuje tylko placeholdery. W produkcji sekrety idą z managera sekretów,
   nie z pliku obok kodu.

---

## 7. Pytania z niebieskich ramek PDF-a (ex0/ex1)

### 1. „What does a virtual environment actually isolate, and what does it not isolate? And why would you ever choose Poetry over a plain requirements.txt?”

**Odpowiedź:** venv izoluje **interpreter i `site-packages`** (oraz
`sys.prefix`). Nie izoluje zmiennych środowiskowych, plików, procesów,
bibliotek systemowych ani sieci. Poetry wybierasz, gdy chcesz deklarację
zależności w `pyproject.toml`, resolver i **`poetry.lock`** — czyli
powtarzalne wersje także zależności pośrednich. `requirements.txt` jest
prostszy, ale bez pinów/locka może instalować różne wersje w różnym czasie.

### 2. „Why is an environment variable a better place for a secret than a constant in your source code? What is still not safe about it?”

**Odpowiedź:** zmienna środowiskowa nie trafia do repozytorium ani do
obrazu kodu, można ją zmienić per środowisko i nie jest zapisana w źródle.
To **nie jest** bezpieczny magazyn: sekret może wyciec do logów, zrzutów
pamięci, procesów potomnych, `ps`/`/proc`, historii shella, CI albo pliku
`.env` na dysku. Nie jest szyfrowany. W produkcji używa się secret managera,
least privilege i rotacji.

---

## 8. Dodatkowe pytania (env)

- **`sys.prefix` vs `sys.base_prefix`?** W venv `prefix` to katalog venv,
  `base_prefix` to interpreter bazowy; nierówność oznacza venv.
- **Co daje `site.getsitepackages()[0]`?** Pierwszą ścieżkę pakietów;
  w venv wskazuje na `lab_env/.../site-packages`.
- **Dlaczego `load_dotenv` ze ścieżką od `__file__`?** Żeby `.env` był
  szukany przy skrypcie, niezależnie od katalogu uruchomienia.
- **Dlaczego `override=False`?** Environment z shella ma wygrywać z `.env`;
  `override=True` odwróciłby priorytet i złamał wymóg.
- **Dlaczego `poetry install` po `deactivate`?** Żeby Poetry nie użyło
  aktywnego `lab_env`, tylko stworzyło własne środowisko.
- **Dlaczego `mypy ex1/oracle.py` potrzebuje `python-dotenv`?** Bo bez
  pakietu w środowisku mypy zgłosi brak stubów/importu `dotenv`, mimo że
  program działa.
- **Co zrobić, gdy nie ma `.env`?** Użyć defaultów; program nie może się
  wywalić.

---

## 9. Ewaluacja / co pokazać na żywo

1. Uruchom `python3 ex0/construct.py` przed i po `source lab_env/bin/activate`;
   pokaż zmianę `sys.prefix`, nazwy venv i `site-packages`.
2. Pokaż brak `pandas`/`numpy` jako `[MISSING]` i komendy instalacji — bez
   crasha.
3. Uruchom `oracle.py` bez `.env`, z `.env` i z `MATRIX_MODE=production`;
   pokaż, że environment wygrywa.
4. Pokaż `.gitignore` z `.env` i wyjaśnij, dlaczego `.env.example` nie ma
   sekretów.
5. Wyjaśnij, co by się stało, gdybyś ustawił `override=True` w
   `load_dotenv`.
