# M08 — The Matrix: defense notes

What the module is really about: **the environment your code runs in**.

| Exercise | Folder | Files | Concept |
|---|---|---|---|
| ex0 | `ex0/` | `construct.py` | virtual environments, detection, paths |
| ex01 | `ex01/` | `loading.py`, `requirements.txt`, `pyproject.toml` | dependencies: pip vs Poetry |
| ex02 | `ex02/` | `oracle.py`, `.env.example`, `.gitignore` | configuration and secrets |

Authorized (ex0): `sys`, `os`, `site`, `print()`.

---

## ex0 — `construct.py`

### What it must do

1. Detect whether it runs inside a virtual environment.
2. Print the current interpreter (`sys.executable`).
3. Print the venv name and its path when inside one.
4. Print the package installation path (`site-packages`).
5. When outside: print instructions for creating/activating a venv.

### Detection — the reliable way

```python
in_venv = sys.prefix != sys.base_prefix
```

- `sys.prefix` — where the current interpreter "lives" (the venv, if active).
- `sys.base_prefix` — the interpreter it was created from (the base install).
- Equal → global; different → venv.
- `os.environ.get("VIRTUAL_ENV")` also works for venv/conda, but is empty in some setups.
  The `prefix` comparison is the one to explain at the defense.

Name of the venv: `os.path.basename(sys.prefix)`.
Package path: `site.getsitepackages()` (list) or
`[p for p in sys.path if p.endswith("site-packages")]`.

### Expected output — outside

```
MATRIX STATUS: You're still plugged in
Current Python: /usr/bin/python3.11
Virtual Environment: None detected
WARNING: You're in the global environment!
The machines can see everything you install.
To enter the construct, run:
python -m venv matrix_env
source matrix_env/bin/activate   # On Unix
matrix_env\Scripts\activate      # On Windows
Then run this program again.
```

### Expected output — inside

```
MATRIX STATUS: Welcome to the construct
Current Python: /path/to/matrix_env/bin/python
Virtual Environment: matrix_env
Environment Path: /path/to/matrix_env
SUCCESS: You're in an isolated environment!
Safe to install packages without affecting the global system.
Package installation path:
/path/to/matrix_env/lib/python3.11/site-packages
```

### Build order

1. `main()` reads `in_venv`, `sys.executable`, `sys.prefix`.
2. Two print paths (`if in_venv: ... else: ...`) — two functions is cleaner and easier to grade:
   `show_inside()` / `show_outside()`.
3. Test both ways:
   ```bash
   python3 construct.py
   python3 -m venv matrix_env && source matrix_env/bin/activate
   python3 construct.py
   deactivate
   ```

### Pitfalls

- Using `sys.executable` as the "venv path" — it's the interpreter binary, not the environment root.
- Detecting with `"VIRTUAL_ENV" in os.environ` only — conda/uv/poetry do it differently.
- Hardcoding `/usr/bin/python3.11` — must come from `sys.executable`.
- `site.getsitepackages()` can be missing in some embedded builds — fall back to `sys.path` scan.

---

## ex01 — `loading.py`

### What it must do

- Use **pandas** (data), **numpy** (math), **matplotlib** (plot); `requests` optional.
- Work when a dependency is missing → print a clear message instead of a traceback.
- Print the installed version of each dependency.
- Provide **both** dependency files: `requirements.txt` (pip) and `pyproject.toml` (Poetry).
- Produce a plot file (e.g. `matrix_analysis.png`).

### Graceful imports

```python
try:
    import pandas as pd
    HAS_PANDAS = True
except ImportError:
    HAS_PANDAS = False
```

Then `check_dependencies()` prints `[OK] pandas (2.1.0) - Data manipulation ready` or
`[MISSING] pandas - install with: pip install -r requirements.txt`.

Version without importing the package (works even if the import fails):

```python
from importlib.metadata import version, PackageNotFoundError
```

### Expected output shape

```
LOADING STATUS: Loading programs...
Checking dependencies:
[OK] pandas (2.1.0) - Data manipulation ready
[OK] requests (2.31.0) - Network access ready
[OK] matplotlib (3.7.2) - Visualization ready
Analyzing Matrix data...
Processing 1000 data points...
Generating visualization...
Analysis complete!
Results saved to: matrix_analysis.png
```

### The two dependency files

`requirements.txt` (pip):

```
pandas==2.1.0
numpy==1.26.0
matplotlib==3.7.2
requests==2.31.0
```

`pyproject.toml` (Poetry):

```toml
[tool.poetry]
name = "loading"
version = "0.1.0"
description = "Matrix data loading demo"
authors = ["you <you@example.com>"]

[tool.poetry.dependencies]
python = "^3.10"
pandas = "^2.1.0"
numpy = "^1.26.0"
matplotlib = "^3.7.2"
requests = "^2.31.0"
```

### What to say at the defense

- **pip + requirements.txt**: flat list of pins, installed into the *current* environment; no resolver
  guarantees across projects, no lockfile by default.
- **Poetry**: `pyproject.toml` declares ranges, `poetry.lock` pins the full resolved tree (reproducible),
  and it manages the venv for you.
- Both are "the same idea": declare dependencies, reproduce the environment.

### Pitfalls

- `import pandas` at the top without `try` — traceback on a clean machine, fails the "graceful" rule.
- Matplotlib in headless/SSH: call `matplotlib.use("Agg")` before `pyplot` import, or `savefig` fails.
- Writing versions by hand instead of reading them — a version mismatch is the first thing an evaluator notices.
- `pyproject.toml` without `[tool.poetry]` section — Poetry won't see it.
- This machine may not have pandas/poetry installed: create a venv and install, or the ex01 demo is unverifiable.

---

## ex02 — `oracle.py`

### What it must do

- Load config from environment variables, `.env` as the development default.
- Required keys: `MATRIX_MODE`, `DATABASE_URL`, `API_KEY`, `LOG_LEVEL`, `ZION_ENDPOINT`.
- Validate: unknown `MATRIX_MODE` → warning; missing key → clear message, not a traceback.
- Environment variables must **override** `.env`.
- Ship `.env.example` (no secrets) and `.gitignore` containing `.env`.

### Precedence (this is the exam question)

```
os.environ  >  .env file  >  default value in code
```

`load_dotenv()` by default does **not** override existing environment variables
(`override=False`), which gives exactly the precedence above. With `override=True` you would
break the "env overrides .env" requirement.

### Expected output shape

```
ORACLE STATUS: Reading the Matrix...
Configuration loaded:
Mode: development
Database: Connected to local instance
API Access: Authenticated
Log Level: DEBUG
Zion Network: Online
Environment security check:
[OK] No hardcoded secrets detected
[OK] .env file properly configured
[OK] Production overrides available
The Oracle sees all configurations.
```

### Build order

1. `.env.example` with placeholder values, `.gitignore` with `.env`.
2. `load_dotenv()`, then read each key with `os.getenv(..., default)`.
3. A `Config` dataclass (or dict) + `validate()` that collects missing keys.
4. Print in the exact shape above; different text for development/production.

### Pitfalls

- Committing `.env` — automatic fail of the security part.
- `load_dotenv(override=True)` — reverses the required precedence.
- Printing the real `API_KEY` — mask it (`secret123` → `sec***`).
- No `.env` present → must still run with defaults/warnings, not crash.

---

## Defense Q&A

**Q: What is a virtual environment, really?**
A directory with its own `python` symlink and its own `site-packages`, plus a `pyvenv.cfg`.
Activating it only changes `PATH` and `VIRTUAL_ENV`; `sys.prefix` then points at that directory.

**Q: How do you detect it?**
`sys.prefix != sys.base_prefix`. Mention `VIRTUAL_ENV` as a secondary signal.

**Q: Why not install globally?**
Version conflicts between projects, no reproducibility, and on modern distros
`pip install` globally is blocked (PEP 668 "externally managed environment").

**Q: pip vs Poetry?**
Requirements file + manual venv vs `pyproject.toml` + lockfile + managed venv.
Poetry solves the full graph; pip pins only what you wrote.

**Q: Why is `pyproject.toml` the modern standard?**
PEP 518/621: one declarative file for metadata, dependencies and tool config,
replacing `setup.py`.

**Q: Why `.env` instead of constants in code?**
12-factor config: same artifact deployed everywhere, secrets out of git,
different values per environment without a rebuild.

**Q: `.env` vs environment variables?**
`.env` is a local convenience file; the real environment wins in production
(containers, CI). `load_dotenv()` respects that by default.

**Q: What does `[OK] No hardcoded secrets detected` actually check?**
In practice: that the script reads values via `os.getenv` and never contains a literal key,
and that `.env` is ignored by git.

---

## Resources

- `venv`: <https://docs.python.org/3/library/venv.html>
- `sys.prefix` / `base_prefix`: <https://docs.python.org/3/library/sys.html#sys.prefix>
- `site`: <https://docs.python.org/3/library/site.html>
- `importlib.metadata`: <https://docs.python.org/3/library/importlib.metadata.html>
- pip requirements: <https://pip.pypa.io/en/stable/reference/requirements-file-format/>
- Poetry: <https://python-poetry.org/docs/pyproject/>
- `pyproject.toml` spec: <https://packaging.python.org/en/latest/specifications/pyproject-toml/>
- python-dotenv: <https://pypi.org/project/python-dotenv/>
- 12-factor config: <https://12factor.net/config>
- PEP 668 (externally managed): <https://peps.python.org/pep-0668/>
