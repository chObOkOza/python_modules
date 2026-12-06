# P07–P10 — defense preparation

Four study guides, one per module. Each contains:

- what the module is really about, in one table;
- **per exercise**: files, required signatures, exact expected output, build order, pitfalls;
- a **defense Q&A** section with the questions actually asked at peer-evaluation;
- links to the official docs / best tutorial for each concept.

| Module | Guide | Exercises | Your status |
|---|---|---|---|
| M01–M06 | [M01-M06_REFRESHER.md](M01-M06_REFRESHER.md) | recall: OOP, exceptions, collections, files, ABC, imports | done |
| M07 — DataDeck | [M07/DEFENSE.md](M07/DEFENSE.md) | ex0, ex1, ex2 | **ex0 done**, ex1–ex2 to write |
| M08 — The Matrix | [M08/DEFENSE.md](M08/DEFENSE.md) | ex0, ex01, ex02 | not started |
| M09 — Cosmic Data | [M09/DEFENSE.md](M09/DEFENSE.md) | ex0, ex1, ex2 | not started |
| M10 — FuncMage | [M10/DEFENSE.md](M10/DEFENSE.md) | ex0–ex4 | not started |

## How to use them

1. Read the **build order** for one exercise, then close the file and write the code.
2. Run it and compare with the **expected output** in the guide.
3. Do the **self-check** commands (`flake8`, `mypy`, the one-liners).
4. Before the defense, read only the **Q&A** section and answer out loud, without looking.
5. If you can't answer one, go back to that section — that's exactly what they'll ask.

## Environment (needed for M08 and M09)

```bash
cd M07            # or M08 / M09 — one venv per module is fine
python3 -m venv .venv
source .venv/bin/activate
pip install pydantic            # M09
pip install pandas numpy matplotlib requests   # M08 ex01
pip install python-dotenv       # M08 ex02
python3 -m pip install flake8 mypy
```

Currently missing on this machine: `pandas`, `pydantic`, `python-dotenv` (M08/M09 need them).

## What is *not* in these files

No complete solutions. The guides give the spec, the design, the exact strings and the traps —
you still write the code. That is deliberate: the evaluation is oral and live ("now add a third
stage", "why is this abstract?"), and code you haven't written you can't defend.

If you get stuck on one exercise, the fast path is: write what you have, run it, and ask for a
review of the error — that's 10 minutes instead of an evening.

## Order I'd suggest

1. **M07 ex1 + ex2** — you already know the concepts; ~3 h total. Unlocks P07 evaluation.
2. **M08** — small, concrete, no algorithms; ~3 h. Good confidence builder.
3. **M09** — pydantic is verbose but mechanical; ~3 h.
4. **M10** — the most code, but each file is independent; ~4 h.

Total ~13 h, which is a few evenings — not a weekend panic.
