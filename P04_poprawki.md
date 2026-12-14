# P04 — kontrakt, stan faktyczny i co poprawić

Ten plik jest notatką do samodzielnego przepisania. Opisane niżej
poprawki są już zastosowane w kodzie repo; sekcje pokazują, co było
zmienione i dlaczego.

Wnioski na start: **P04 miał jeden wyraźny mismatch outputu** — ex0 używał
`===` zamiast `---` — oraz nieobsłużony błąd zapisu w ex1/ex2. Oba są już
poprawione: `flake8`, `mypy` i `mypy --strict` są czyste, ex1/ex2 dają
output 1:1, a błąd zapisu nie wypisuje już fałszywego `Data saved`.
Ex3 działa przy istniejącym `ancient_fragment.txt`; pozostaje tylko brak
pliku testowego dla ex3.

Zasada: **kontrakt z PDF-a > działanie kodu > wygoda i upiększenia.**

---

## 1. Kontrakt P04

Źródło: `P04new.pdf`, rozdziały III–VII.

| Ex | Plik | Authorized | Wymagane API | Output / wymagania |
|---|---|---|---|---|
| 0 | `ex0/ft_ancient_text.py` | `import sys`, `sys.argv`, `len()`, `open()`, `import typing`, `typing.IO`, `io.read()`, `io.close()`, `print()` | odczyt pliku z `argv`, nagłówki/stopki jak `cat`; obsługa błędów | `=== Cyber Archives Recovery ===`, `Accessing file '...'`, `---`, treść, `---`, `File '...' closed.` |
| 1 | `ex1/ft_archive_creation.py` | jw. + `io.write()`, `input()` | dopisać `#` na końcu każdej linii, wyświetlić, zapytać o nazwę, zapisać | `Transform data:`, `---`, treść z `#`, `Enter new file name (or empty):`, `Saving data...`, `Data saved in file '...'.` |
| 2 | `ex2/ft_stream_management.py` | jw. + `sys.stdin`, `sys.stdout`, `sys.stderr`, `io.readline()`, `io.flush()` | błędy na `stderr` z prefiksem `[STDERR]`; wejście bez `input()` | `[STDERR] Error opening file 'foo': ...`; prompt przez `stdout.write` + `flush`; `readline().strip()` |
| 3 | `ex3/ft_vault_security.py` | `open()`, `read()`, `write()`, `print()` | `secure_archive(filename, action="read", content="") -> tuple[bool, str]`; **`with` obowiązkowo** | `(False, "[Errno 2] ...")`, `(True, 'treść')`, `(True, 'Content successfully written to file')` |

Ważne:

- `with` jest dozwolone **dopiero od ex3**. W ex0–ex2 nie używamy go;
  zamykanie robimy ręcznie przez `try/finally`.
- Standardowe typy `str`, `int`, `float`, `list`, `dict`, `set`, `tuple`
  i ich metody/konstruktory są dozwolone.
- P04 III.2 mówi, że przykłady outputu są „suggested”, a komunikaty można
  dostosować, **ale core structure ma zostać**. Separator `---` jest
  częścią struktury, nie dowolnym komunikatem.
- Wszystkie funkcje mają mieć type hints; `mypy` ma być czyste (tu nie ma
  celowego błędu typu jak w P02).

---

## 2. Stan faktyczny

Komendy:

```bash
cd "Python Modules/P04"

flake8 --max-line-length=79 ex0 ex1 ex2 ex3
mypy ex0 ex1 ex2 ex3
mypy --strict ex0 ex1 ex2 ex3
```

Wyniki:

- `flake8` — **0 błędów**.
- `mypy` — **0 błędów**.
- `mypy --strict` — **0 błędów**.

Testy z plikiem `ancient_fragment.txt` (najlepiej w katalogu tymczasowym,
żeby nie dopisywać plików do repo):

```bash
tmp=$(mktemp -d)
cp "Python Modules/P04"/ex*/*.py "$tmp"/
printf '[FRAGMENT 001] Digital preservation protocols established 2087\n[FRAGMENT 002] Knowledge must survive the entropy wars\n[FRAGMENT 003] Every byte saved is a victory against oblivion\n' > "$tmp/ancient_fragment.txt"
cd "$tmp"

python3 ft_ancient_text.py ancient_fragment.txt
python3 ft_ancient_text.py foo
printf '\n' | python3 ft_archive_creation.py ancient_fragment.txt
printf 'new_fragment.txt\n' | python3 ft_archive_creation.py ancient_fragment.txt
python3 ft_stream_management.py foo 2>err.txt
python3 ft_vault_security.py
```

Output względem PDF-a:

| Ex | Stan |
|---|---|
| 0 | Separator `---` / `---`; struktura i puste linie poprawne. Przy pliku bez końcowego `\n` opcjonalna poprawka z sekcji 4 nadal może się przydać. |
| 1 | **1:1** z PDF-em przy istniejącym pliku; zapis `new_fragment.txt` działa. Błąd zapisu (`OSError`) daje `Data not saved.`, bez fałszywego `Data saved`. |
| 2 | **1:1** przy istniejącym pliku; błąd `foo` idzie na `stderr`, nie na `stdout`. Błąd zapisu ma prefiks `[STDERR]` i nie crashuje. |
| 3 | **1:1** przy istniejącym `ancient_fragment.txt`; bez pliku program nie crashuje, ale pokazuje `(False, ...)` i `Nothing to write`. |

---

## 3. Twarde poprawki (zastosowane)

### 3.1. ex0 — separator `===` zamiast `---`

W `ex0/ft_ancient_text.py:21` i `:23` było:

```python
print("===\n")
print(content)
print("===")
```

PDF pokazuje:

```text
---
[treść]
---
```

Poprawiono oba separatory na `---`:

```python
print("---\n")
print(content)
print("---")
```

Dlaczego to ważne: P04 III.2 daje luz na **komunikaty**, ale mówi też
„core structure must be maintained”. `===` zmieniał strukturę nagłówka,
która w przykładzie jest `---`. To nie był błąd runtime — program
działał — ale output nie był 1:1. `flake8` i `mypy` tego nie złapią,
bo to string.

### 3.2. ex1 i ex2 — zapis bez `finally`

W `ex1/ft_archive_creation.py:54-55` było:

```python
out.write(new_content)
out.close()
```

W `ex2/ft_stream_management.py:59-60` było analogicznie.

Problem: `out.write()` i `out.close()` mogą rzucić `OSError` (np. pełny
dysk, zerwane połączenie, zamknięty deskryptor). `write()` jest
buforowany, więc błąd może pojawić się dopiero przy `close()`, gdy bufor
jest opróżniany. Wtedy:

1. wyjątek leci w górę;
2. `out.close()` **nie wykona się** albo sam rzuci;
3. plik zostaje otwarty lub częściowo zapisany;
4. program kończy się tracebackiem, mimo że PDF mówi o graceful
   handling.

`finally` istnieje właśnie po to, żeby sprzątanie wykonało się niezależnie
od tego, czy `try` zakończył się sukcesem, czy wyjątkiem. Nie wolno tu
użyć `with` — w ex1/ex2 `with` jest zabronione; to jest celowe: najpierw
masz napisać `try/finally` ręcznie, a `with` poznajesz w ex3.

Kształt zastosowany w kodzie:

```python
try:
    out.write(new_content)
    out.close()
except OSError as e:
    print(f"Error writing file '{new_name}': {e}")
    print("Data not saved.")
else:
    print(f"Data saved in file '{new_name}'.")
finally:
    try:
        out.close()
    except OSError:
        pass
```

Kluczowa kolejność: **`out.close()` przed komunikatem o sukcesie**.
`print("Data saved...")` w `try` przed `close()` byłby kłamstwem, gdy
`close()` nie zdoła opróżnić bufora. `else` wykonuje się tylko wtedy, gdy
`write()` i `close()` zakończyły się bez `OSError`; `except` wypisuje
`Data not saved.` i nie ma potem żadnego „saved”. Drugi `close()` w
`finally` jest bezpieczny (na zamkniętym pliku to no-op) i domyka plik,
gdy `write()` rzucił przed pierwszym `close()`; jego `OSError` jest
połykany, bo błąd został już zaraportowany. To celowe, minimalne
zabezpieczenie, nie ukrywanie błędu.

W `ex2` komunikat o błędzie ma iść na `stderr` z prefiksem `[STDERR]` —
najspójniej tak jak w reszcie Twojego `ft_stream_management.py`, czyli
`print(f"[STDERR] Error writing file '{new_name}': {e}", file=sys.stderr)`
(zamiast `sys.stderr.write(...)`, żeby trzymać jeden styl). `close()` w
`finally` gwarantuje zwolnienie deskryptora; `except` wokół `write()` i
`close()` sprawia, że błąd jest komunikatem, a nie crashem.

Dlaczego `close()` jest ważny: `open()` zwraca buforowany strumień.
Dane mogą siedzieć w buforze RAM, zanim trafią na dysk; `close()`
opróżnia bufor i zwalnia deskryptor. Bez tego możesz stracić dane albo
wyciec deskryptory.

### 3.3. ex3 — brak pliku testowego

W `ex3/ft_vault_security.py:26` jest:

```python
result = secure_archive("ancient_fragment.txt")
```

W repo P04 **nie ma** `ancient_fragment.txt`. W czystym katalogu program
wypisuje:

```text
Using 'secure_archive' to read from a regular file:
(False, "[Errno 2] No such file or directory: 'ancient_fragment.txt'")

Using 'secure_archive' to write previous content to a new file:
Nothing to write - reading failed
```

PDF pokazuje sukces odczytu i zapis `new_fragment.txt`. Czy to błąd
kodu? Nie — `secure_archive` działa poprawnie; brakuje **danych
testowych**. PDF każe oddawać tylko pliki `.py`, więc nie commituj
`ancient_fragment.txt` do repo. Do testu utwórz go lokalnie, poza repo,
albo w katalogu tymczasowym:

```bash
printf '[FRAGMENT 001] Digital preservation protocols established 2087\n[FRAGMENT 002] Knowledge must survive the entropy wars\n[FRAGMENT 003] Every byte saved is a victory against oblivion\n' > ancient_fragment.txt
python3 ex3/ft_vault_security.py
rm ancient_fragment.txt
```

Nie dodawaj automatycznego tworzenia pliku w `ft_vault_security()`:
to dodatkowe zachowanie, a jeśli recenzent podłoży własny
`ancient_fragment.txt`, mógłbyś go nadpisać. Test fixture ma być
zewnętrzny.

---

## 4. Opcjonalne: plik bez końcowego `\n`

`print(content)` dopisuje `\n`. Gdy plik kończy się `\n`, daje to
poprawną pustą linię przed zamykającym `---`. Gdy plik **nie** kończy
się `\n`, `print(content)` dodaje tylko jeden znak końca linii i
zamykający separator przykleja się do ostatniej linii bez pustej linii.

To nie dotyczy przykładu z PDF-a (tam plik ma końcowe `\n`), więc nie
jest twardym wymogiem. Jeśli chcesz mieć odporność na oba przypadki,
użyj `end=""` i jawnego sterowania pustymi liniami:

```python
print("---")
print()
print(content, end="")
if content and not content.endswith("\n"):
    print()
print()
print("---")
```

Mechanizm: `end=""` nie dodaje automatycznego `\n`; warunek `if content and
not content.endswith("\n"):` dopisuje brakujący enter tylko dla niepustego
pliku bez końcowego `\n` (bez `if content` pusty plik dostałby nadmiarową
pustą linię); dodatkowy `print()` tworzy wymaganą pustą linię przed `---`.

To jest **opcjonalne ulepszenie**. Nie mieszaj go z poprawką separatora;
separator `---` jest już poprawiony, więc ewentualnie zajmij się tylko
końcówką pliku.

---

## 5. Mechanizmy pod obronę

### 5.1. Co zwraca `open()`?

W trybie tekstowym `open()` zwraca `io.TextIOWrapper` — buforowany
strumień tekstowy. W adnotacjach typów `mypy` widzi to jako
`typing.IO[str]`. To nie jest string ani lista; to uchwyt do deskryptora
plikowego z metodami `read()`, `write()`, `close()`.

### 5.2. Dlaczego osobne `try` na `open()` i na `read()`?

Jeśli `open()` rzuci `FileNotFoundError`, zmienna `file` w ogóle nie
powstanie. Gdybyś od razu w `finally` napisał `file.close()`,
dostałbyś `UnboundLocalError` i zamaskował prawdziwy błąd. Dlatego:

1. pierwszy `try` obejmuje tylko `open()` i kończy się `return` przy
   błędzie;
2. drugi `try` obejmuje `read()` i ma `finally` z `close()`;
3. `close()` wykonuje się tylko wtedy, gdy plik faktycznie istnieje.

To jest odpowiedź na pytanie „dlaczego nie zamykasz w pierwszym
`except`?” — bo przy błędzie `open()` nie ma czego zamykać.

### 5.3. `finally` vs `with`

`finally` to ręczna gwarancja sprzątania. `with` to cukier syntaktyczny:
`with open(...) as f` wywołuje `f.__enter__()`, a na wyjściu zawsze
`f.__exit__()` — także przy `return` i wyjątku. `__exit__` zamyka plik.
Dlatego ex3 może być krótszy i bezpieczniejszy, ale ex0–ex2 celowo
ćwiczą ręczne `try/finally`.

### 5.4. Trzy strumienie

- `sys.stdout` (fd 1) — normalny output; można przekierować do pliku.
- `sys.stderr` (fd 2) — błędy; zostaje na ekranie nawet przy
  `program > out.txt`.
- `sys.stdin` (fd 0) — wejście; `readline()` zwraca linię z `\n`,
  dlatego `.strip()`.

`sys.stdout.write()` nie dodaje `\n`. Jeśli prompt nie ma `\n`, a stdout
jest buforowany blokowo (np. do pliku), prompt może nie pojawić się
przed `readline()`. Dlatego `flush()` wypycha bufor.

### 5.5. Transformacja `#`

`content.splitlines()` dzieli tekst na linie bez końcowych `\n`.
Dla każdej linii dopisujesz `#` i `\n`, więc wynik zachowuje strukturę
linii. Uważaj na plik bez końcowego `\n`: `splitlines()` i tak zwróci
ostatnią linię, a dopisanie `#\n` doda enter. To jest zgodne z
przykładem.

### 5.6. Wzorzec `(bool, str)` w ex3

`secure_archive()` nie rzuca wyjątku na zewnątrz — tłumaczy go na wynik:

- `(True, treść)` — sukces odczytu;
- `(False, komunikat)` — błąd;
- `(True, "Content successfully written to file")` — sukces zapisu.

Zaleta: wołający nie może zostać zaskoczony wyjątkiem. Wada: musi
sprawdzić flagę. Na obronie powiedz, że to „błąd jako wartość”, a nie
ukrywanie wyjątku.

---

## 6. Weryfikacja

```bash
cd "Python Modules/P04"

flake8 --max-line-length=79 ex0 ex1 ex2 ex3
mypy ex0 ex1 ex2 ex3
mypy --strict ex0 ex1 ex2 ex3

tmp=$(mktemp -d)
cp ex*/*.py "$tmp"/
printf '[FRAGMENT 001] Digital preservation protocols established 2087\n[FRAGMENT 002] Knowledge must survive the entropy wars\n[FRAGMENT 003] Every byte saved is a victory against oblivion\n' > "$tmp/ancient_fragment.txt"
cd "$tmp"

python3 ft_ancient_text.py
python3 ft_ancient_text.py foo
python3 ft_ancient_text.py ancient_fragment.txt

printf '\n' | python3 ft_archive_creation.py ancient_fragment.txt
printf 'new_fragment.txt\n' | python3 ft_archive_creation.py ancient_fragment.txt

python3 ft_stream_management.py foo 2>err.txt
cat err.txt

python3 ft_vault_security.py
```

Oczekiwane:

- `flake8`, `mypy`, `mypy --strict` — pusto.
- ex0 — `---` po `Accessing`, potem treść, `---`, `File ... closed.`
- ex1 — `Transform data:`, linie z `#`, `Data saved in file ...`.
- ex2 — `[STDERR] Error opening file 'foo': ...` tylko na stderr.
- ex3 — `(True, ...)` dla regularnego pliku i `(True, 'Content successfully written to file')`.
- Wszystkie skrypty kończą się kodem `0`.

---

## 7. Zmiany zastosowane w repo

```text
ex0/ft_ancient_text.py
  - print("===\n")
  + print("---\n")
  - print("===")
  + print("---")

  (opcjonalnie, dla pliku bez końcowego \n)
  - print(content)
  + print(content, end="")
  + if content and not content.endswith("\n"):
  +     print()
  + print()


ex1/ft_archive_creation.py
  - out.write(new_content)
  - out.close()
  - print(f"Data saved in file '{new_name}'.")
  + try:
  +     out.write(new_content)
  +     out.close()
  + except OSError as e:
  +     print(f"Error writing file '{new_name}': {e}")
  +     print("Data not saved.")
  + else:
  +     print(f"Data saved in file '{new_name}'.")
  + finally:
  +     try:
  +         out.close()
  +     except OSError:
  +         pass


ex2/ft_stream_management.py
  - out.write(new_content)
  - out.close()
  - print(f"Data saved in file '{new_name}'.")
  + try:
  +     out.write(new_content)
  +     out.close()
  + except OSError as e:
  +     print(f"[STDERR] Error writing file '{new_name}': {e}",
  +           file=sys.stderr)
  +     print("Data not saved.")
  + else:
  +     print(f"Data saved in file '{new_name}'.")
  + finally:
  +     try:
  +         out.close()
  +     except OSError:
  +         pass


ex3/ft_vault_security.py
  (bez zmian w kodzie; utwórz ancient_fragment.txt tylko do testu,
   poza repo, i usuń go po sprawdzeniu)
```

`with` dodajesz tylko w ex3 — już tam jest. Nie przenoś go do ex0–ex2;
PDF tego zabrania.

---

## 8. Ściąga na obronę

1. **Co zwraca `open()`?**
   `io.TextIOWrapper` w runtime; `typing.IO[str]` w typach. To strumień,
   nie treść pliku.

2. **Dlaczego `open()` jest w osobnym `try`?**
   Bo przy błędzie `open()` nie ma obiektu pliku; `close()` w `finally`
   dałby `UnboundLocalError`.

3. **Po co `close()`?**
   Opróżnia bufor i zwalnia deskryptor. Bez tego dane mogą nie trafić na
   dysk, a system może odmówić otwarcia kolejnego pliku.

4. **Czym różni się `finally` od `with`?**
   `finally` to ręczne sprzątanie; `with` to protokół
   `__enter__`/`__exit__`, który sam zamyka plik także przy wyjątku i
   `return`. `with` jest dozwolone dopiero w ex3.

5. **Dlaczego błędy na `stderr`?**
   Bo `stdout` można przekierować do pliku; błąd w `stdout`
   zanieczyściłby dane. `stderr` zostaje na ekranie.

6. **Po co `flush()` przed `readline()`?**
   Bo `stdout` bez `\n` może być buforowany; bez `flush()` prompt nie
   pojawi się przed oczekiwaniem na wejście.

7. **Dlaczego `secure_archive()` zwraca tuple, a nie rzuca?**
   Bo błąd jest wartością: wołający dostaje `(False, komunikat)` i nie
   musi łapać wyjątku. To wzorzec result type, nie ukrywanie błędu.
