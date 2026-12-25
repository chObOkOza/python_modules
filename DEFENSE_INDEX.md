# Python Modules — defense preparation

## Current curriculum (after the module merge)

| Module | Guide | What it covers | Your status |
|---|---|---|---|
| **P01** | [P01-P04_DEFENSE.md](P01-P04_DEFENSE.md) | OOP: classes, `self`, inheritance, encapsulation, properties | done |
| **P02** | [P01-P04_DEFENSE.md](P01-P04_DEFENSE.md) | exceptions: handling, raising, custom types, `finally` | done |
| **P03** | [P01-P04_DEFENSE.md](P01-P04_DEFENSE.md) | collections: list/tuple/dict/set, comprehensions, generators | done |
| **P04** | [P01-P04_DEFENSE.md](P01-P04_DEFENSE.md) | files: `open`, modes, encoding, `with`, streams | done |
| **P05bis** | _to write_ | packages, venv, dependencies, `.env`, imports, circular deps | not started |
| **P06bis** | [P06bis_DEFENSE.md](P06bis_DEFENSE.md) | ABC, abstract factory, capabilities, strategy | done (code) |
| **P09** | [P09_guidance.md](P09_guidance.md) + [P09_DEFENSE.md](P09_DEFENSE.md) | Pydantic v2: models, fields, validators, nesting, errors | done (code) |
| **P10** (optional) | [M10/DEFENSE.md](M10/DEFENSE.md) | lambda, HOF, closures, `functools`, decorators | not started |

The four new PDFs (`P05bis`, `P06bis`, `P09`, `P10`) are **merges** of the old modules:

| New | Old contents |
|---|---|
| P05bis | M06 (imports) + M08 (venv / pip / Poetry / dotenv) |
| P06bis | M05 (ABC, polymorphism) + M07 (factory, capabilities, strategy) |
| P09 | M09 (Pydantic) — unchanged |
| P10 | M10 (functional) — optional |

## Mapping of the legacy guides

The old guide filenames stay valid, but the exercise numbers changed:

| Old guide / exercise | New location |
|---|---|
| M05 ex0–ex2 (DataProcessor, stream, pipeline) | **P06bis ex0–ex2** |
| M07 ex0 (factory, Fire + Water, `battle.py`) | **P06bis ex3** — only Fire + Transform families now, package is `ex3/`, plus `capacitor.py` |
| M07 ex1 (capabilities, healing + transform, `capacitor.py`) | **P06bis ex3** — transform only; healing/`DefensiveStrategy` dropped |
| M07 ex2 (strategy, `tournament.py`) | **P06bis ex4** — `NormalStrategy` + `AggressiveStrategy` only |
| M08 ex0 + ex01 (venv, loading) | **P05bis ex0** (one exercise, `construct.py` + `loading.py`) |
| M08 ex02 (dotenv) | **P05bis ex1** (`oracle.py`) |
| M06 (imports, packages) | **P05bis ex2–ex4** (`alchemy/` package, circular imports) |

Quick recall sheet for the old basics: [M01-M06_REFRESHER.md](M01-M06_REFRESHER.md)
(P01–P04 are covered there in short form, in [P01-P04_DEFENSE.md](P01-P04_DEFENSE.md) in depth).

## How to use these files

1. Read a section, close it, explain it out loud in your own words.
2. For the exercise guides: read the **build order**, write the code, compare with the
   **expected output**.
3. Before the defense: read only **Q&A**, answer without looking. Everything you can't answer is
   the list of things to review.
4. `flake8 . && mypy .` before every submission.

## Environment

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pydantic python-dotenv          # P09 / P05bis
pip install pandas numpy matplotlib         # P05bis ex0
pip install flake8 mypy
```

Missing on this machine right now: `pandas`, `pydantic`, `python-dotenv`.

## What is *not* in these files

No complete solutions. The evaluation is oral and live ("now add a third stage", "why is this
abstract?"), so the guides give the spec, the design, the exact strings and the traps — you
still write the code.

If you get stuck: write what you have, run it, and ask for a review of the error.

## Suggested order

1. **P06bis ex3** — you already have 80% of it from the old ex0. ~1 h to adapt.
2. **P06bis ex4** — strategy, ~2 h.
3. **P05bis** — five small exercises, mechanical; ~4 h.
4. **P09** — Pydantic; ~3 h once the models are clear.
5. **P10** — optional, the most code but independent files.
