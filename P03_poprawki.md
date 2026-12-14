# P03 — kontrakt, stan faktyczny i co poprawić

Ten plik jest notatką do samodzielnego przepisania. Opisane niżej
poprawki są już zastosowane w kodzie repo; sekcje pokazują, co było
zmienione i dlaczego.

Wnioski na start: **P03 miał trzy twarde poprawki** — literówkę w nagłówku
ex1, nazwę/komunikat/prompt w ex2 oraz brakującą pustą linię w ex6.
Wszystkie są już w kodzie. Dodatkowo ex3 ma wymóg jakościowy z PDF-a
(„zbiory likely non-empty”), którego obecny dobór liczb nie spełnia
w większości uruchomień, ale nie jest to błąd runtime. Reszta — ex0, ex4,
ex5 — działa i przechodzi lintery.

Zasada: **kontrakt z PDF-a > działanie kodu > wygoda i upiększenia.**

---

## 1. Kontrakt P03

Źródło: `P03new.pdf`, rozdziały V–XI.

| Ex | Plik | Authorized | Wymagane API / struktura | Output / wymagania |
|---|---|---|---|---|
| 0 | `ex0/ft_command_quest.py` | `import sys`, `sys.argv`, `len()`, `print()` | pokazać `sys.argv` bez nazwy programu w numeracji argumentów | `Program name: ft_command_quest.py`, `No arguments provided!`, `Arguments received: N`, `Argument i: ...`, `Total arguments:` |
| 1 | `ex1/ft_score_analytics.py` | `import sys`, `sys.argv`, `len()`, `sum()`, `max()`, `min()`, `print()` | lista wyników, `try/except` na `int()` | `=== Player Score Analytics ===`, `Scores processed: [...]`, `Average score: 1930.0`, `Score range: 800`; przy braku argumentów usage |
| 2 | `ex2/ft_coordinate_system.py` | `import math`, `math.sqrt()`, `input()`, `round()`, `print()` | `get_player_pos() -> tuple[float, float, float]`; pętla retry; tuple | prompt `Enter new coordinates as floats in format 'x,y,z': `, `Invalid syntax`, `Error on parameter 'abc': ...`, dystanse `4.0311` i `4.9244` |
| 3 | `ex3/ft_achievement_tracker.py` | `len()`, `print()`, `import random`, `random.*`, `set()`, `set.union()`, `set.intersection()`, `set.difference()` | `gen_player_achievements() -> set[str]`, min. 4 graczy | zbiory, `All distinct`, `Common`, `Only X has`, `X is missing`; PDF oczekuje, by zbiory były **likely non-empty** |
| 4 | `ex4/ft_inventory_system.py` | `import sys`, `sys.argv`, `len()`, `print()`, `sum()`, `list()`, `round()`, `dict.keys()`, `dict.values()`, `dict.update()` | parsowanie `item:qty`, dict, most/least z tie → pierwszy | output 1:1 z przykładem; `sword:2` redundant, `hello` invalid, `key:value` quantity error |
| 5 | `ex5/ft_data_stream.py` | `next()`, `range()`, `len()`, `print()`, `import typing`, `typing.Generator`, `import random`, `random.*` | `gen_event()`, `consume_event()`; generator w `for` | 1000 eventów, lista 10, `Got event from list`, `Remains in list: []` |
| 6 | `ex6/ft_data_alchemist.py` | `import random`, `random.*`, `print()`, `len()`, `sum()`, `round()` | dwie list comprehensions, dwie dict comprehensions | `=== Game Data Alchemist ===`, pusta linia, `Initial list`, `capitalized`, `Score dict`, `Score average is`, `High scores` |

Ważne:

- P03 **nie pozwala na I/O plików**; wszystko idzie przez `argv`, `input()`
  albo dane w pamięci.
- Standardowe typy `str`, `int`, `float` i ich metody/konstruktory są
  dozwolone. Dlatego `int(arg)`, `float(part)`, `text.split(",")`,
  `name.capitalize()` są legalne, mimo że nie ma ich w tabelce
  `Authorized`.
- `range()` nie jest dozwolone w ex1/ex2/ex3/ex4/ex6; jest tylko w ex5.
- Każda nowa struktura ma być użyta świadomie: listy w ex0–ex2, tuple
  w ex2, sety w ex3, dict w ex4, generatory w ex5, comprehensions w ex6.

---

## 2. Stan faktyczny

Komendy:

```bash
cd "Python Modules/P03"

flake8 --max-line-length=79 ex0 ex1 ex2 ex3 ex4 ex5 ex6
mypy ex0 ex1 ex2 ex3 ex4 ex5 ex6
mypy --strict ex0 ex1 ex2 ex3 ex4 ex5 ex6

(cd ex0 && python3 ft_command_quest.py)
python3 ex0/ft_command_quest.py hello world 42
python3 ex1/ft_score_analytics.py
python3 ex1/ft_score_analytics.py 1500 2300 1800 2100 1950
python3 ex1/ft_score_analytics.py ab ac
printf 'hello world\n1.0 , 2.5, 3.0\n4,abc,5\n4,5,6\n' \
  | python3 ex2/ft_coordinate_system.py
python3 ex3/ft_achievement_tracker.py
python3 ex4/ft_inventory_system.py sword:1 potion:5 shield:2 \
  armor:3 helmet:1 sword:2 hello key:value
python3 ex5/ft_data_stream.py
python3 ex6/ft_data_alchemist.py
```

Wyniki:

- `flake8` — **0 błędów**.
- `mypy` — **0 błędów**.
- `mypy --strict` — **0 błędów**.
- Wszystkie skrypty kończą się kodem `0`.

Output względem PDF-a:

| Ex | Stan |
|---|---|
| 0 | Poprawny, jeśli uruchamiasz z katalogu `ex0/`; z katalogu modułu `sys.argv[0]` pokaże `ex0/ft_command_quest.py`. To nie błąd kodu — to różnica ścieżki wywołania. |
| 1 | Nagłówek jest już `=== Player Score Analytics ===`; reszta outputu poprawna. |
| 2 | Funkcja to `get_player_pos`, komunikat `Invalid syntax`, a prompt kończy się spacją po dwukropku. |
| 3 | Działa, ale przy 14 osiągnięciach i `randint(8, 12)` „Only ...” często jest `set()`. W jednej próbie 30 uruchomień **30/30** miało co najmniej jeden pusty zbiór, a 13/30 wszystkie cztery puste; dokładny wynik zależy od losowania. |
| 4 | **1:1** z PDF-em na przykładzie. `qty <= 0` to dodatkowe zachowanie poza przykładem. |
| 5 | Działa: 1000 eventów, lista 10, `Remains in list: []`. |
| 6 | Jest pusta linia po `=== Game Data Alchemist ===`; reszta poprawna. |

---

## 3. Twarde poprawki (zastosowane)

### 3.1. ex1 — literówka w nagłówku

W `ex1/ft_score_analytics.py:5` było:

```python
print("=== Player Score Analytocs ===")
```

PDF: `=== Player Score Analytics ===`. Po poprawce jest wersja z PDF-a.

Dlaczego to twarde: to nie jest komentarz ani wewnętrzna nazwa — to
literalny nagłówek outputu. Recenzent porównujący output z PDF-em zobaczy
różnicę. `flake8` i `mypy` jej nie złapią, bo to zwykły string.

Poprawiono na:

```python
print("=== Player Score Analytics ===")
```

Efekt: wszystkie trzy przypadki z PDF-a (`valid`, `no args`, `invalid`)
mają poprawny nagłówek.

### 3.2. ex2 — nazwa funkcji, komunikat i prompt

W `ex2/ft_coordinate_system.py` były trzy rzeczy do poprawy; wszystkie są
już zmienione.

**a) Nazwa funkcji.** PDF mówi: „write a function `get_player_pos()`”.
W pliku było:

```python
def get_players_pos() -> tuple[float, float, float]:
```

i wywołania:

```python
pos1 = get_players_pos()
x2, y2, z2 = get_players_pos()
```

To nie jest kosmetyka: nazwa funkcji jest częścią API zadania. Poprawiono
definicję i oba wywołania na `get_player_pos`; sygnatura i logika bez zmian.

**b) Komunikat błędu.** W `ex2/ft_coordinate_system.py:17` było:

```python
print("Invalid suntax")
```

PDF: `Invalid syntax`. Literówkę poprawiono na `Invalid syntax`.

**c) Prompt i spacja.** W `ex2/ft_coordinate_system.py:13` było:

```python
text = input("Enter new coordinates as floats in format 'x,y,z':")
```

`input(prompt)` wypisuje prompt **bez** automatycznej spacji ani nowej
linii. Potem terminal dopisuje to, co wpisze użytkownik — dlatego bez
spacji na końcu promptu powstawało:

```text
...format 'x,y,z':Invalid suntax
```

PDF ma:

```text
...format 'x,y,z': hello world
```

Dodano spację na końcu stringa:

```python
text = input("Enter new coordinates as floats in format 'x,y,z': ")
```

To nie zmienia logiki; zmienia tylko układ znaków w terminalu. `float()`
i tak ignoruje spacje wokół liczby, więc `1.0 , 2.5, 3.0` nadal działa.

Dlaczego `float()` i `split()` są tu legalne: P03 pozwala na standardowe
typy `str`, `int`, `float` i ich metody/konstruktory. `math.sqrt`,
`input`, `round` i `print` są w `Authorized` wprost.

### 3.3. ex6 — brak pustej linii po nagłówku

W `ex6/ft_data_alchemist.py` było:

```python
print("=== Game Data Alchemist ===")
```

a zaraz potem:

```python
print(f"Initial list of players: {players}")
```

PDF pokazuje pustą linię między nagłówkiem a `Initial list`. Dodano
`print()` po nagłówku:

```python
print("=== Game Data Alchemist ===")
print()
```

Dlaczego to ma znaczenie: output z PDF-a jest przykładem struktury; pusta
linia oddziela nagłówek od danych. `flake8` tego nie sprawdzi, bo to
zachowanie runtime.

---

## 4. Wymóg jakościowy / opcjonalne: ex3 i rozmiar zbiorów

PDF w ramce do ex3 mówi:

> Adjust the total number of achievements and how many you pick up for
> each player, so that all the requested sets are likely to be non-empty.

W pliku jest 14 osiągnięć i:

```python
count = random.randint(8, 12)
```

Mechanizm: każdy gracz dostaje 8–12 z 14 elementów. Przy tak dużym
pokryciu:

- `Common` jest prawie zawsze duże;
- `Only X has` jest często `set()`, bo prawie każdy element ma ktoś
  drugi.

W jednej próbie 30 uruchomień co najmniej jeden `Only ...` był pusty
**za każdym razem**; 13/30 miało wszystkie cztery puste. PDF-owy przykład sam
pokazuje `set()`, więc nie jest to błąd runtime — ale ramka wyraźnie
prosi o dobór liczb tak, by zbiory były **likely non-empty**.

Dwie drogi:

1. **Więcej osiągnięć** — np. 20 pozycji (tak zrobił Opus), count 8–12.
   Wtedy `Only` ma szansę być niepuste, a `Common` nadal może być
   niepuste. Trzeba jednak dobrać listę i count, nie tylko kopiować
   liczby.
2. **Mniejszy count** — np. 4–6 z 14. Wtedy `Only` rośnie, ale `Common`
   może stać się puste; to zamiana jednego problemu na drugi.

Nie ma jednej „magicznej” liczby. Na obronie powiedz, co optymalizujesz:
chcesz, żeby wszystkie cztery raporty pokazywały sensowne, niepuste
zbiory. To jest decyzja probabilistyczna, nie deterministyczna.

Klasyfikacja: **wymóg jakościowy z ramki PDF**, nie twardy błąd outputu.
Jeśli eval nie sprawdza niepustości, kod działa; jeśli sprawdza — obecny
dobór jest zbyt „ciasny”.

---

## 5. Inne niuanse, których nie trzeba naprawiać

### 5.1. ex0 — program name zależy od wywołania

`sys.argv[0]` to dokładnie to, czym uruchomiłeś program. Z katalogu
`ex0/`:

```bash
cd ex0
python3 ft_command_quest.py
```

da `Program name: ft_command_quest.py`, jak w PDF. Z katalogu modułu:

```bash
python3 ex0/ft_command_quest.py
```

da `Program name: ex0/ft_command_quest.py`. Kod jest poprawny — PDF
zakłada uruchomienie z katalogu ćwiczenia. Nie dodawaj `split('/')`,
bo to dodatkowa logika bez wymagania.

### 5.2. ex4 — `qty <= 0`

Plik odrzuca ilości `<= 0`:

```python
if qty <= 0:
    print(f"Quantity error for '{item}': must be positive")
    continue
```

PDF mówi tylko, że quantity ma być `int`; nie mówi wprost, że zero jest
nielegalne. To dodatkowe zabezpieczenie, które chroni przed dzieleniem
przez zero przy `total == 0`. Klasyfikacja: **opcjonalne ulepszenie**.
Jeśli eval poda `sword:0`, output będzie inny niż „surowe” PDF, ale
program nie crashuje. Uzasadnienie na obronie: zero sztuk psuje
procenty i jest semantycznie bezużyteczne.

### 5.3. ex5 — „gen_event() again”

PDF: „Then create a list of ten tuples generated by `gen_event()` again.”
Plik po 1000 `next(stream)` robi kolejne 10 `next(stream)` na tym samym
generatorze. To nadal jest `gen_event()`, tylko kontynuowany — generator
jest nieskończony. Nie ma różnicy w outputcie. Jeśli recenzent zapyta:
„dlaczego nie tworzysz nowego generatora?”, odpowiedź brzmi: „bo
`gen_event()` jest nieskończony; kontynuacja daje kolejne 10 zdarzeń,
a nowy generator nie zmieniłby niczego poza stanem”.

`consume_event()` używa `events.pop(index)`; to usuwa element i zwraca
go w jednym kroku. Pętla `for event in consume_event(events)` kończy się
sama, gdy lista jest pusta — `StopIteration` jest obsługiwany przez
`for`.

---

## 6. Mechanizmy pod obronę

### 6.1. `sys.argv`

`sys.argv` to lista stringów:

- `argv[0]` — nazwa programu/ścieżka wywołania;
- `argv[1:]` — argumenty użytkownika.

`len(sys.argv)` liczy też nazwę programu, dlatego `Total arguments: 1`
przy braku argumentów. W Twoim `ex0` pomijasz `argv[0]` pętlą `while i <
len(sys.argv):` od `i = 1` — dzięki temu masz od razu numer argumentu bez
`enumerate()` i nie kopiujesz ani nie mutujesz listy. Alternatywa z ramki
PDF-a to cięcie `sys.argv[1:]` (tworzy nową listę bez `argv[0]`, w
odróżnieniu od `pop(0)`, które zepsułoby oryginał i późniejsze `len`).

### 6.2. Listy i parsowanie w ex1

`int(arg)` może rzucić `ValueError`; `try/except` łapie zły argument i
pozwala przejść do kolejnego. Dobry trafia do `scores.append(int(arg))`.
Po pętli `if not scores` odróżnia „brak argumentów” od „były, ale
wszystkie złe”. `sum`, `max`, `min`, `len` są w `Authorized`.

### 6.3. Tuple i retry w ex2

`x, y, z = text.split(",")` rozpakowuje listę. Jeśli części nie są trzy,
Python rzuca `ValueError` („too many/not enough values to unpack”) i
`except ValueError` pozwala zapytać ponownie. `float(part)` może rzucić
`ValueError`; `to_float()` zamienia go na komunikat z parametrem.
Tuple jest niemutowalny — po utworzeniu `(x, y, z)` nie zmienisz
współrzędnej w środku, co pasuje do „zapisanego faktu”. Dodatkowo w
`__main__` masz `except (EOFError, KeyboardInterrupt):`, więc przerwanie
wejścia (`Ctrl+D` / `Ctrl+C`) kończy program czysto zamiast tracebackiem.

### 6.4. Sety w ex3

Set przechowuje unikalne elementy. `union` = wszystko razem,
`intersection` = wspólne, `difference` = tylko moje. `set()` jest
konstruktorem; pusty set drukuje się jako `set()`, bo `{}` w Pythonie
jest pustym słownikiem. To jest odpowiedź na pytanie z PDF-a.

### 6.5. Dict i tie w ex4

Dict zachowuje kolejność wstawiania (Python 3.7+). Dzięki temu „pierwszy
z linii komend” przy remisie jest naturalny: pętla `for item in items`
idzie w kolejności wstawienia, a porównania są ostre (`>` i `<`), więc
przy równych wartościach zostaje pierwszy. Gdyby użyć `>=`, remis
przechodziłby na późniejszy element — to byłby błąd względem PDF.

### 6.6. Generatory w ex5

`yield` zawiesza funkcję i zapamiętuje jej stan. `next(stream)` wznawia
od następnego `yield`. `gen_event()` jest nieskończony, więc 1000
wywołań nie tworzy 1000-elementowej listy w pamięci. `consume_event()`
też jest generatorem; `for` pobiera z niego elementy aż do wyczerpania
listy.

### 6.7. Comprehensions w ex6

`[name.capitalize() for name in players]` mapuje; `[name for name in
players if name == name.capitalize()]` filtruje; `{name: random...}`
buduje dict; `{name: score for ... if score > avg}` filtruje dict.
Warunek `name == name.capitalize()` jest równoważny „pierwsza litera
wielka, reszta mała” i nie wymaga `isupper()`.

---

## 7. Weryfikacja

```bash
cd "Python Modules/P03"

flake8 --max-line-length=79 ex0 ex1 ex2 ex3 ex4 ex5 ex6
mypy ex0 ex1 ex2 ex3 ex4 ex5 ex6
mypy --strict ex0 ex1 ex2 ex3 ex4 ex5 ex6

(cd ex0 && python3 ft_command_quest.py)
(cd ex0 && python3 ft_command_quest.py hello world 42)

python3 ex1/ft_score_analytics.py
python3 ex1/ft_score_analytics.py 1500 2300 1800 2100 1950
python3 ex1/ft_score_analytics.py ab ac

printf 'hello world\n1.0 , 2.5, 3.0\n4,abc,5\n4,5,6\n' \
  | python3 ex2/ft_coordinate_system.py

python3 ex3/ft_achievement_tracker.py
python3 ex4/ft_inventory_system.py sword:1 potion:5 shield:2 \
  armor:3 helmet:1 sword:2 hello key:value
python3 ex5/ft_data_stream.py
python3 ex6/ft_data_alchemist.py
```

Oczekiwane:

- `flake8`, `mypy`, `mypy --strict` — pusto.
- ex1 — nagłówek `Analytics`, `Average score: 1930.0`, `Score range: 800`.
- ex2 — prompt `... 'x,y,z': ` ze spacją, `Invalid syntax`, dystanse
  `4.0311` i `4.9244`.
- ex4 — output 1:1 z PDF-em.
- ex5 — 1000 linii `Event ...`, potem `Built list of 10 events`,
  `Remains in list: []`.
- ex6 — pusta linia po nagłówku.

---

## 8. Zmiany zastosowane w repo

```text
ex1/ft_score_analytics.py
  - print("=== Player Score Analytocs ===")
  + print("=== Player Score Analytics ===")


ex2/ft_coordinate_system.py
  - def get_players_pos() -> tuple[float, float, float]:
  + def get_player_pos() -> tuple[float, float, float]:

  - print("Invalid suntax")
  + print("Invalid syntax")

  - text = input("... format 'x,y,z':")
  + text = input("... format 'x,y,z': ")

  - pos1 = get_players_pos()
  + pos1 = get_player_pos()
  - x2, y2, z2 = get_players_pos()
  + x2, y2, z2 = get_player_pos()


ex6/ft_data_alchemist.py
  print("=== Game Data Alchemist ===")
  + print()
  print(f"Initial list of players: {players}")
```

Opcjonalnie, jeśli chcesz spełnić ramkę ex3:

```text
ex3/ft_achievement_tracker.py
  - 14-elementowa lista + random.randint(8, 12)
  + ok. 20-elementowa lista + count 8–12
    (albo inny dobór, który daje wszystkie cztery raporty niepuste)
```

`qty <= 0` w ex4 zostaw, jeśli umiesz obronić; to nie jest wymóg PDF-a,
tylko zabezpieczenie przed dzieleniem przez zero.

---

## 9. Ściąga na obronę

1. **Jak w Twoim `ex0` pomijasz nazwę programu i jakie są alternatywy?**
   W `ex0` iteruję pętlą `while i < len(sys.argv):` od `i = 1`, więc mam od
   razu numer argumentu bez nieautoryzowanego `enumerate()`. Alternatywa:
   cięcie `sys.argv[1:]` (tworzy nową listę bez mutowania oryginału — w
   przeciwieństwie do `pop(0)`, które zepsułoby późniejsze `len(sys.argv)`).

2. **Dlaczego `int(arg)` w `try`?**
   Bo użytkownik może podać `"ab"`; `int()` rzuca `ValueError`, a pętla
   ma iść dalej i zebrać tylko poprawne wyniki.

3. **Dlaczego tuple w ex2?**
   Współrzędna to komplet `(x, y, z)`; tuple jest niemutowalny, więc nie
   podmienisz jednej współrzędnej przez przypadek.

4. **Dlaczego set w ex3?**
   Osiągnięcia są unikalne; `union`/`intersection`/`difference` to
   dokładnie trzy pytania z PDF-a. Pusty set drukuje `set()`, bo `{}`
   to dict.

5. **Dlaczego ręczne most/least w ex4?**
   Bo `max()/min()` nie są w `Authorized` dla ex4, a ostre `>`/`<`
   pilnują remisu: wygrywa pierwszy element z linii komend.

6. **Czym różni się `yield` od `return`?**
   `return` kończy funkcję; `yield` oddaje wartość i zawiesza funkcję,
   żeby wznowić ją przy kolejnym `next()`.

7. **Dlaczego `name == name.capitalize()`?**
   Bo `capitalize()` zamienia pierwszą literę na wielką, a resztę na
   małą; równość oznacza, że imię już było poprawnie zapisane.
