# Przygotowanie do obrony P01–P04

Ten plik jest materiałem do nauki i przepowiadania na głos, nie zmienia
kodu. Zakres: **P01, P02, P03, P04** — tylko te moduły mają w repo
pliki `.py`. P05/P06 dojdą, gdy będą gotowe.

Miks źródeł:

- **Opus** — twardy kontrakt z PDF-a, `Authorized`, kolejność `except`,
  pułapki outputu i „co by było, gdyby inaczej”.
- **DeepSeek** — jedna karta na plik, proste zdania, praktyczne awarie
  (dzielenie przez zero, otwarty plik, brak argumentu).
- **Neon** — modele mentalne: stos, MRO, deskryptor, bufor `stdout`,
  generator, oraz zadania „na żywo”.

Zasada odpowiedzi na obronie:

> **kontrakt → mechanizm → skutek → co by było, gdyby inaczej**

Nie recytuj definicji. Wskaż linijkę w kodzie, powiedz, co się dzieje
krok po kroku, i dopiero potem nazwij mechanizm.

---

## 0. Schemat odpowiedzi na każde pytanie

1. **Kontrakt:** czego wymaga PDF? (`Authorized`, output, nazwa, `with`).
2. **Mechanizm:** co robi Python pod spodem? (stos, MRO, `finally`,
   deskryptor, bufor, generator).
3. **Skutek:** co z tego wynika dla programu i outputu?
4. **Alternatywa:** co by się stało, gdyby zrobić inaczej?

Przykład:

> „`finally` wykonuje się zawsze, bo Python odkłada `return` do momentu,
> w którym zamknie blok `finally`. Gdybym dał `return` w `finally`,
> połknąłbym wyjątek i program udawałby sukces.”

To jest odpowiedź kompletna: mechanizm + konsekwencja + alternatywa.

---

# P01 — OOP, dziedziczenie, `Stats`

## 1. Karta 60 sekund

- **ex0:** `if __name__ == "__main__"` + zmienne + `print`; opcjonalnie
  shebang.
- **ex1:** klasa `Plant` z `show()`; 3 instancje.
- **ex2:** `grow()` i `age()` mutują stan; 7 dni; przyrost z różnicy,
  nie z literału.
- **ex3:** konstruktor z danymi początkowymi; 5 roślin; `show()` bez zmian.
- **ex4:** `_height`/`_age`; `set_` waliduje; `get_` czyta.
- **ex5:** `Flower`, `Tree`, `Vegetable`; `super().__init__` i
  `super().show()`; zero duplikacji.
- **ex6:** `Stats` zagnieżdżone; `Tree.Stats`; `@staticmethod`,
  `@classmethod`; funkcja `display_stats` poza klasą.

## 2. Co musisz umieć mechanicznie

### `if __name__ == "__main__"`

`__name__` to `"__main__"` tylko przy bezpośrednim uruchomieniu. Przy
imporcie jest nazwą modułu, więc kod testowy się nie wykona. To chroni
import przed skutkami ubocznymi.

### Klasa, obiekt, `self`

Klasa to przepis; obiekt to instancja w pamięci. `Plant("Rose", 25, 30)`
tworzy obiekt i woła `__init__`, przekazując go jako `self`. `self.name`
zapisuje atrybut w **tym** obiekcie, nie globalnie.

### `_height` vs `__height`

- `_height` — konwencja „protected”; PDF tego wymaga.
- `__height` — name mangling do `_Plant__height`; utrudnia dziedziczenie
  i nie jest tym, o co prosi PDF.

### Konstruktor i walidacja

`Plant.__init__` ustawia `_height = 0.0`, a potem woła `self.set_height`.
Dzięki temu wartości startowe też przechodzą przez walidację. `Plant("X",
-5, 10)` wypisze błąd i zostawi wysokość `0.0`.

### `super()` i MRO

`class Flower(Plant)` dziedziczy wszystko. `super().__init__` woła
`Plant.__init__`; bez tego `_height` i `_age` nie istnieją i `show()`
rzuci `AttributeError`. `super().show()` woła wersję z rodzica, a potem
dodajesz swoje linie.

### `@staticmethod` vs `@classmethod`

- `@staticmethod` nie dostaje `self` ani `cls` — czysta funkcja
  pomocnicza (`is_older_than_year(age)`).
- `@classmethod` dostaje `cls`; `create_anonymous` robi
  `return cls("Unknown plant", 0.0, 0)` — **trzy** argumenty — więc działa
  dla podklas o tej samej sygnaturze `__init__`. Uwaga: w Twoim kodzie
  `Flower.__init__` wymaga **czterech** argumentów (dodatkowo `color`), więc
  `Flower.create_anonymous()` rzuci `TypeError: Flower.__init__() missing 1
  required positional argument: 'color'`, dopóki `color` nie ma wartości
  domyślnej lub `Flower` nie nadpisze `create_anonymous`.

### `Stats` i polimorfizm

`Stats` jest klasą zagnieżdżoną w `Plant`. `Tree.Stats(Plant.Stats)`
dziedziczy liczniki i dodaje `shade`. `self.Stats()` w `Plant.__init__`
jest polimorficzne: dla `Tree` znajduje `Tree.Stats`, więc drzewo od razu
dostaje właściwy typ statystyk. `display_stats` przyjmuje `Plant` i działa
dla wszystkich podklas — to polimorfizm.

### `grow()` a `nutritional_value`

W ex5 `Vegetable.age()` zwiększa `nutritional_value`, `grow()` nie. PDF
pokazuje po 20 iteracjach `grow(2.1)` + `age()` wynik `20`, nie `40`.
Gdyby obie metody zwiększały licznik, output przestałby się zgadzać.

## 3. Pytania i odpowiedzi

| Pytanie | Odpowiedź |
|---|---|
| Po co `if __name__ == "__main__"`? | Żeby kod testowy nie uruchamiał się przy imporcie; `__name__` jest `"__main__"` tylko przy bezpośrednim starcie. |
| Po co shebang? | Pierwsza linia `#!` mówi systemowi, jak uruchomić plik; `env` szuka `python3` w `PATH`, więc działa na różnych maszynach. |
| Klasa vs obiekt? | Klasa to definicja/przepis; obiekt to instancja z własnymi wartościami atrybutów. |
| Czym jest `self`? | Referencją do obiektu, na którym wywołano metodę; Python przekazuje go jako pierwszy argument. |
| Dlaczego `_height`, nie `__height`? | PDF prosi o konwencję „protected” z jednym podkreślnikiem; dwa podkreślniki uruchamiają mangling. |
| Po co konstruktor woła setter? | Żeby dane startowe też przechodziły przez walidację; jedna ścieżka sprawdzania. |
| Po co `super().__init__`? | Żeby zainicjalizować wspólne atrybuty z klasy bazowej bez kopiowania kodu. |
| Po co `super().show()`? | Żeby najpierw wypisać część wspólną, a potem dodatki podklasy; reuse, nie duplikacja. |
| Static vs class method? | Static nie dostaje nic; classmethod dostaje `cls` i może tworzyć instancje podklas (przy zgodnej sygnaturze `__init__`). |
| Dlaczego `display()` nie zwiększa `_show_calls`? | Bo `display()` jest metodą `Stats`, a licznik `_show_calls` rośnie przez `add_show()` w `Plant.show()`. |
| Dlaczego `grow()` nie zwiększa nutritional value? | Bo PDF oczekuje `20` po 20 iteracjach `grow` + `age`; licznik zwiększa tylko `age()`. |

## 4. Zadania „na żywo”

1. **Dodaj shebang do ex0.**
   `#!/usr/bin/env python3`, potem `chmod +x`, `./ft_garden_intro.py`.
2. **Dodaj nowy typ rośliny, np. `Herb`.**
   Dziedzicz po `Plant`, `super().__init__`, własny atrybut, `show()` z
   `super().show()` + jedna linia.
3. **Dodaj licznik podlań.**
   Do `Stats` dodaj **nowe** pole `_water_calls` i metodę `add_water()`
   (wzorowane na istniejących `_show_calls`/`add_show()`; w obecnym kodzie
   ich nie ma), w `Plant` metodę `water()`, a w `display()` dopisz fragment.
4. **Spraw, by `Flower.create_anonymous()` działał bez `TypeError`.**
   Nadpisz `create_anonymous` w `Flower` (albo dodaj domyślne `color: str =
   "unknown"`) i pokaż, że wtedy `cls(...)` zwraca instancję `Flower`.
5. **Pokaż walidację.**
   `rose.set_height(-5)` i pokaż, że `show()` nadal pokazuje starą
   wartość.

## 5. Pułapki

- Usuń `super().__init__` z `Flower` → `AttributeError` przy `show()`.
- Zmień `_height` na `__height` → `Tree`/`Vegetable` nie widzą pola.
- `Plant("X", -5, 10)` → błąd i `0.0`, nie wyjątek.
- W ex5 `grow()` nie zwiększa `nutritional_value`; nie „poprawiaj” tego.
- W ex6 `Stats` musi być enkapsulowane; licznik `show` rośnie w `show()`.

## 6. Weryfikacja

```bash
cd "Python Modules/P01"
flake8 --max-line-length=79 ex0 ex1 ex2 ex3 ex4 ex5 ex6
mypy ex0 ex1 ex2 ex3 ex4 ex5 ex6
mypy --strict ex0 ex1 ex2 ex3 ex4 ex5 ex6
python3 ex0/ft_garden_intro.py
python3 ex1/ft_garden_data.py
python3 ex2/ft_plant_growth.py
python3 ex3/ft_plant_factory.py
python3 ex4/ft_garden_security.py
python3 ex5/ft_plant_types.py
python3 ex6/ft_garden_analytics.py
```

Wszystkie trzy narzędzia dają 0. Ex0 ma opcjonalnie brak pustej linii;
PDF mówi, że nie ma strict output check. Shebang jest opcjonalny, ale
eval może o niego poprosić na żywo.

---

# P02 — wyjątki, `finally`, `Authorized`

## 1. Karta 60 sekund

- **ex0:** `int()` na `"abc"` → `ValueError`; `try` wokół wywołania.
- **ex1:** `raise ValueError` dla `< 0` i `> 40`; granice 0 i 40 przechodzą.
- **ex2:** cztery różne wyjątki; osobne `except`; jeden `try` może mieć
  wiele `except`; `type()` zakazane; celowy błąd `mypy`.
- **ex3:** `GardenError(Exception)`, `PlantError`/`WaterError` dziedziczą;
  `except GardenError` łapie oba.
- **ex4:** `water_plant` + `capitalize`; `try/except/finally`; `return`
  po błędzie; `finally` zamyka.

## 2. Co musisz umieć mechanicznie

### Błąd to obiekt lecący w górę stosu

`int("abc")` tworzy `ValueError`. Jeśli funkcja go nie złapie, wyjątek
idzie do wywołującego, aż ktoś go złapie albo program się wywali.
`try` wyznacza strefę, w której wyjątek jest przechwytywany.

### `except` i dziedziczenie

`except PlantError` łapie `PlantError` i jego podklasy, ale **nie**
`WaterError` — to rodzeństwo. `except GardenError` łapie oba, bo oba są
podklasami. Kolejność ma znaczenie: ogólny `except GardenError` przed
`PlantError` sprawia, że drugi blok jest martwy.

### `raise`

`raise ValueError(...)` to samodzielne zgłoszenie błędu, gdy dane są
poprawne typem, ale bezsensowne wartością (100°C, -50°C). `0` i `40` są
poprawne, bo warunki to `< 0` i `> 40`.

### `finally` i `return`

`finally` wykonuje się przy sukcesie, wyjątku i `return`. `return` w
`except` nie opuszcza funkcji natychmiast — najpierw wykonuje `finally`,
potem wraca. `return` w `finally` połknąłby wyjątek; tego nie robimy.

### `with` w P02?

Nie ma. P02 nie robi I/O; `with` jest tematem P04/ex3. Jeśli ktoś myli
te projekty, to jest właśnie miejsce, żeby to rozdzielić.

### Celowy błąd `mypy`

`"abc" + 5` ma błąd typu. PDF mówi: „mypy will display an error... that’s
its job”. Zostaw faulty code; jeśli chcesz czysty `mypy`, dodaj
`# type: ignore[operator]` i umiej wyjaśnić, co ukrywasz.

## 3. Pytania i odpowiedzi

| Pytanie | Odpowiedź |
|---|---|
| Po co różne typy błędów? | Bo typ mówi, co można zrobić: złe dane → odrzuć i leć dalej; błąd programisty → nie kontynuuj. |
| Jak złapać wiele typów jednym `try`? | Kilka `except` pod jednym `try` albo krotka `except (A, B)`. `type()` jest zakazane. |
| Kiedy własne wyjątki? | Gdy wbudowane są zbyt ogólne; `PlantError` od razu mówi, że problem dotyczy rośliny. |
| Jak pomaga dziedziczenie? | `except GardenError` łapie `PlantError` i `WaterError`, bo są podklasami. |
| Po co sprzątać przy błędzie? | Zasoby są procesowe: otwarty plik/blokada zostają po wyjątku i psują kolejne uruchomienia. |
| Jak `finally` to gwarantuje? | Python wykonuje go przy każdym wyjściu z `try`, także przy `return` i wyjątku. |
| Dlaczego `return` w `finally` jest zły? | Połyka wyjątek; program wygląda na sukces, choć błąd wystąpił. |
| Dlaczego `except` ma kolejność? | Interpreter bierze pierwszy pasujący; ogólny przed szczegółowym czyni szczegółowy martwym. |
| Dlaczego `Tomatio` przechodzi? | Bo `str.capitalize()` zamienia pierwszą literę na wielką, **a resztę na małe** — `"Tomatio"` już spełnia ten format (za to `"TOMATO"` lub `"ToMato"` odpadną). To błąd danych testowych. |
| Po co `# type: ignore[operator]`? | Żeby wyciszyć tylko ten jeden błąd `mypy`; nie usuwa faulty code i nie ukrywa innych błędów. |

## 4. Pułapki i eksperymenty

1. **Usuń `try/except` w ex0** → `"abc"` przerywa program tracebackiem.
2. **Dodaj test `"0"` i `"40"`** → przechodzą; `"41"` i `"-1"` rzucają.
3. **Usuń `except TypeError` w ex2** → operacja 3 wywala program.
4. **Daj `except GardenError` przed `PlantError`** → drugi blok nigdy
   się nie wykona.
5. **Daj `return` w `finally`** → wyjątek zostaje połknięty; to błąd.
6. **W pierwszym teście w `ex4` zmień `"Lettuce"` na `"lettuce"`** (potem
   cofnij) → drugi test w ogóle się nie wykona, a `Closing watering system`
   wypisze się raz. Dowód, że `return` z `except` przerywa funkcję, ale
   `finally` nadal się wykonuje.

## 5. Stan przed obroną

- `flake8` — 0.
- `mypy` — 1 celowy błąd w ex2 (`str + int`).
- `mypy --strict` — dodatkowo lambda w ex3, jeśli jej nie ruszysz.
- Zrobione: `range(5)` → lista, `super()` → jawne klasy bazowe,
  `"Tomatio"` → `"Tomato"`; ex4 daje teraz `Watering Tomato: [OK]`.
  Szczegóły w `P02_poprawki.md`.

## 6. Weryfikacja

```bash
cd "Python Modules/P02"
flake8 --max-line-length=79 ex0 ex1 ex2 ex3 ex4
mypy ex0 ex1 ex2 ex3 ex4
mypy --strict ex0 ex1 ex2 ex3 ex4
python3 ex0/ft_first_exception.py
python3 ex1/ft_raise_exception.py
python3 ex2/ft_different_errors.py
python3 ex3/ft_custom_errors.py
python3 ex4/ft_finally_block.py
```

---

# P03 — kolekcje, `argv`, generatory

## 1. Karta 60 sekund

- **ex0:** `sys.argv`; `argv[0]` to program; w Twoim kodzie pętla `while`
  od `i = 1` pomija nazwę bez `enumerate()`; `len` liczy program.
- **ex1:** lista wyników; `int()` w `try`; `sum/max/min`; usage, gdy brak.
- **ex2:** `get_player_pos`; tuple; `split(",")`, `float`, retry.
- **ex3:** sety; `union/intersection/difference`; pusty set to `set()`.
- **ex4:** dict; parsowanie `item:qty`; most/least z tie → pierwszy;
  `dict.update`.
- **ex5:** generatory; `yield`, `next`, `consume_event`; 1000 eventów.
- **ex6:** list/dict comprehensions; `capitalize`; średnia i high scores.

## 2. Co musisz umieć mechanicznie

### `sys.argv`

Lista stringów. `argv[0]` to nazwa/ścieżka programu; reszta to argumenty.
`len(sys.argv)` liczy program, dlatego `Total arguments: 1` przy braku
argumentów. W Twoim `ex0` używasz `while i < len(sys.argv):` od `i = 1`
(dostajesz numer bez nieautoryzowanego `enumerate()`). Alternatywa z ramki
PDF-a to cięcie `[1:]`, które tworzy nową listę; `pop(0)` mutowałoby
oryginał i psuło późniejsze `len`.

### Lista vs tuple

Lista jest mutowalna i ma zmienny rozmiar; tuple jest niemutowalna i
stała. Współrzędne `(x, y, z)` to komplet, którego nie podmieniasz w
miejscu; dodatkowo wygodnie się rozpakowuje. W `__main__` w `ex2` masz
`except (EOFError, KeyboardInterrupt):`, więc `Ctrl+D`/`Ctrl+C` kończy
program czysto bez tracebacka.

### Set

Set przechowuje unikalne elementy i nie ma kolejności. `union` =
wszystko, `intersection` = wspólne, `difference` = tylko moje. Pusty set
drukuje `set()`, bo `{}` to pusty dict.

### Dict i tie

Dict pamięta kolejność wstawiania. Przy `most/least` ostre `>` i `<`
sprawiają, że przy remisie zostaje pierwszy element. `>=`/`<=`
przesunęłyby wybór na późniejszy — to byłby błąd względem PDF.

### Generator

`yield` zawiesza funkcję i zapamiętuje stan. `gen_event()` jest
nieskończony, więc 1000 `next()` nie tworzy 1000-elementowej listy.
`consume_event()` losuje indeks, `pop` usuwa i zwraca element; `for`
kończy się, gdy generator rzuci `StopIteration`.

### Comprehensions

`[name.capitalize() for name in players]` mapuje;
`[name for name in players if name == name.capitalize()]` filtruje;
`{name: score for ...}` buduje dict; `{name: s for ... if s > avg}`
filtruje dict. `capitalize()` jest dozwolone przez ogólne zasady P03.

## 3. Pytania i odpowiedzi

| Pytanie | Odpowiedź |
|---|---|
| Jak pominąć nazwę programu? | W moim `ex0` używam `while i < len(sys.argv):` od `i = 1`; alternatywy to slicing `sys.argv[1:]` lub `if i == 0: continue`. |
| Co się stanie z `1500 abc 2000`? | `int("abc")` rzuci `ValueError`; `except` wypisze błąd, a stats policzą się z `[1500, 2000]`. |
| Dlaczego tuple, nie lista? | Współrzędna ma stały rozmiar i nie powinna być mutowana; tuple jest niezmienny i rozpakowuje się `x, y, z = pos`. |
| Dlaczego set, nie lista? | Unikalność i gotowe `union/intersection/difference`. |
| Jak drukuje się pusty set? | `set()`, bo `{}` to pusty słownik. |
| Jak działa tie w ex4? | Dict pamięta kolejność; ostre `>`/`<` zostawiają pierwszy. |
| Czym różni się `yield` od `return`? | `return` kończy funkcję; `yield` oddaje wartość i zawiesza funkcję do następnego `next()`. |
| Co się dzieje po wyczerpaniu generatora? | `StopIteration`; `for` traktuje to jako normalne zakończenie. |
| Czy `consume_event` zmienia listę? | Tak, celowo: `pop` usuwa element z listy wołającego. |
| Dlaczego nie `max()`/`min()` w ex4? | Bo nie ma ich w `Authorized` dla ex4; pętla z ostrym `>` pilnuje remisu. |

## 4. Zadania „na żywo”

1. Uruchom ex1 z `1500 abc 2000` — pokaż, że złe dane są pomijane.
2. Uruchom ex4 z `a:2 b:2` — most/least wskazują `a`.
3. Uruchom ex4 z `sword:0` — pokaż decyzję: odrzucenie lub 0%.
4. Uruchom ex5 i pokaż, że `Remains in list` maleje do `[]`.
5. Dodaj nowe osiągnięcie do listy `ACHIEVEMENTS` w `ex3` i pokaż, że
   `missing` się zmienia.
6. Dodaj piątego gracza w `ex3` (np. `eve = gen_player_achievements()`) i
   dopisz go do `union`/`intersection`/`difference` — pokaż, czemu `ex3`
   nie używa jeszcze `dict` (słowniki wchodzą dopiero w `ex4`).

## 5. Pułapki

- `range()` tylko w ex5; w ex1–ex4 i ex6 nie jest dozwolone.
- `max()`/`min()` w ex4 poza `Authorized`; użyj pętli.
- `int("abc")` → `ValueError`; nie parsuj go poza `try`.
- Brak wyników → `if not scores` przed dzieleniem przez zero.
- `set()` vs `{}`; nie myl ich w odpowiedzi.
- `qty <= 0` to opcjonalne zabezpieczenie, nie wymóg PDF.
- `Only ... has` może być puste; to nie crash, ale ramka PDF prosi o
  dobór liczb tak, by było likely non-empty.

## 6. Stan przed obroną

Zrobione: `Analytocs` → `Analytics`, `get_players_pos` →
`get_player_pos`, `Invalid suntax` → `Invalid syntax`, prompt `': '`
ze spacją, pusta linia po nagłówku ex6. Szczegóły w `P03_poprawki.md`.

## 7. Weryfikacja

```bash
cd "Python Modules/P03"
flake8 --max-line-length=79 ex0 ex1 ex2 ex3 ex4 ex5 ex6
mypy ex0 ex1 ex2 ex3 ex4 ex5 ex6
mypy --strict ex0 ex1 ex2 ex3 ex4 ex5 ex6
(cd ex0 && python3 ft_command_quest.py)
python3 ex1/ft_score_analytics.py 1500 2300 1800 2100 1950
printf 'hello world\n1.0 , 2.5, 3.0\n4,abc,5\n4,5,6\n' \
  | python3 ex2/ft_coordinate_system.py
python3 ex3/ft_achievement_tracker.py
python3 ex4/ft_inventory_system.py sword:1 potion:5 shield:2 \
  armor:3 helmet:1 sword:2 hello key:value
python3 ex5/ft_data_stream.py
python3 ex6/ft_data_alchemist.py
```

---

# P04 — pliki, strumienie, `with`

## 1. Karta 60 sekund

- **ex0:** `open` + `read` + `close` w `finally`; obsługa `OSError`;
  output `---`.
- **ex1:** dopisz `#` do linii; zapytaj o nazwę; zapisz `"w"`.
- **ex2:** błędy na `stderr`; wejście przez `sys.stdin.readline`, nie
  `input()`; `flush`.
- **ex3:** `with`; `secure_archive` zwraca `(bool, str)`; odczyt/zapis.

## 2. Co musisz umieć mechanicznie

### `open()`

W trybie tekstowym zwraca `io.TextIOWrapper` — buforowany strumień.
`mypy` widzi `typing.IO[str]`. To uchwyt, nie treść; treść daje
`.read()`.

### Osobne `try` na `open` i `read`

Jeśli `open()` rzuci, zmienna `file` nie powstanie; `close()` w `finally`
dałby `UnboundLocalError`. Dlatego pierwszy `try` tylko otwiera i
kończy `return`; drugi `try` czyta i ma `finally` z `close()`.

### `finally` vs `with`

`finally` to ręczne sprzątanie; `with` wywołuje `__enter__` i zawsze
`__exit__` (także przy `return` i wyjątku). W P04 `with` jest dozwolone
dopiero od ex3; w ex0–ex2 celowo ćwiczysz `try/finally`.

### `OSError` i `UnicodeDecodeError`

`FileNotFoundError`, `PermissionError`, `IsADirectoryError` to podklasy
`OSError`; jeden `except OSError` łapie je razem. `UnicodeDecodeError`
nie jest `OSError`; plik binarny może go rzucić przy `.read()`.

### Strumienie

`stdout` (1) to wyniki, `stderr` (2) to błędy, `stdin` (0) to wejście.
`stdout.write()` nie dodaje `\n`; bez `flush()` prompt może nie pojawić
się przed `readline()`. `readline()` zostawia `\n`, dlatego `.strip()`;
`input()` sam usuwa `\n` i rzuca `EOFError` przy EOF.

### `secure_archive`

Zwraca `(True, treść)` / `(False, komunikat)`, nie rzuca. `with`
gwarantuje zamknięcie. To wzorzec „błąd jako wartość”; wołający musi
sprawdzić flagę, ale nie może zostać zaskoczony wyjątkiem.

## 3. Pytania i odpowiedzi

| Pytanie | Odpowiedź |
|---|---|
| Co zwraca `open()`? | `io.TextIOWrapper` w runtime; `typing.IO[str]` w typach; uchwyt, nie treść. |
| Dlaczego osobne `try`? | Bo przy błędzie `open()` nie ma obiektu; `close()` w `finally` dałby `UnboundLocalError`. |
| Po co `close()`? | Opróżnia bufor i zwalnia deskryptor; bez tego dane mogą nie trafić na dysk, a FD wycieka. |
| `finally` vs `with`? | `finally` ręczne; `with` to `__enter__`/`__exit__`, zamyka także przy wyjątku i `return`. |
| Dlaczego `OSError`? | `FileNotFoundError`/`PermissionError`/`IsADirectoryError` są podklasami; jeden `except` obsługuje wiele. |
| Czym jest `UnicodeDecodeError`? | Błąd dekodowania tekstu, nie `OSError`; np. plik binarny. |
| Po co `stderr`? | `stdout` można przekierować do pliku; błędy nie mogą zanieczyszczać danych. |
| Po co `flush()`? | `stdout` bez `\n` może być buforowany; `flush` wypycha prompt przed `readline()`. |
| `input()` vs `readline()`? | `input` sam wypisuje prompt i usuwa `\n`; `readline` zostawia `\n`, stąd `.strip()`. |
| `"w"`, `"a"`, `"x"`? | `"w"` tworzy/nadpisuje, `"a"` dopisuje, `"x"` tworzy nowy i rzuca `FileExistsError`. |
| Po co tuple w `secure_archive`? | Błąd jako wartość; wołający sprawdza flagę i nie musi łapać wyjątku. |

## 4. Zadania „na żywo” i testy brzegowe

| Test | Oczekiwany wynik |
|---|---|
| `ex0` bez argumentów / dwa argumenty | `Usage: ft_ancient_text.py <file>` |
| `ex0` z `foo` | `Errno 2` (No such file or directory) |
| `ex0` z `/etc/shadow` (Linux) | `Errno 13` (Permission denied — w PDF jest BSD-owe `/etc/master.passwd`) |
| `ex0` z `/tmp` | `Errno 21` (Is a directory — podklasa `OSError`), bez crasha |
| `ex0` z `/bin/ls` | błąd odczytu (`UnicodeDecodeError`), potem `File ... closed.`, bez crasha |
| `ex1`/`ex2`: Enter lub `Ctrl+D` | `Not saving data.` |
| `ex2` z `foo > /dev/null` | `[STDERR] ...` zostaje na ekranie (a przy `2>/dev/null` znika) |
| `ex3` bez `ancient_fragment.txt` | `(False, ...)` i `Nothing to write` (brak fixture, nie crash) |
| `ex0` na pliku bez końcowego `\n` | sprawdź pustą linię przed zamykającym `---` |

## 5. Pułapki

- `with` w ex0–ex2 jest zabronione; nie przenoś go z ex3.
- `print(content)` doda `\n`; przy pliku bez końcowego `\n` separator
  może się przykleić. To edge case, nie crash.
- `out.write()`/`out.close()` poza `try/finally` — błąd zapisu może
  zostawić otwarty plik i wywalić program.
- `close()` nie jest opcjonalne; bufor może nie zostać opróżniony.
- `UnicodeDecodeError` nie jest `OSError`; nie łapiesz go samym
  `except OSError`.
- `/etc/master.passwd` w tym środowisku daje `Errno 2`, nie `Errno 13`;
  to różnica środowiska, nie kodu.

## 6. Stan przed obroną

Zrobione: `===` → `---` w ex0, `write`/`close` w
`try/except/else/finally` w ex1–ex2, bez fałszywego `Data saved` przy
`OSError`. Ex3 nie wymaga zmiany kodu; do testu utwórz
`ancient_fragment.txt` poza repo. Szczegóły w `P04_poprawki.md`.

## 7. Weryfikacja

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

---

# Wspólne pytania „ponad projektami”

| Pytanie | Odpowiedź |
|---|---|
| Czym różni się błąd składni od wyjątku? | Błąd składni (`SyntaxError`) powstaje przed uruchomieniem; wyjątek w runtime. |
| Kiedy `try` jest za szerokie? | Gdy łapie też błędy programisty, które powinny wywalić program; łap konkretne typy. |
| Dlaczego `except Exception` bywa złe? | Łapie wszystko, także literówki i błędy logiczne; utrudnia diagnozę. |
| Co to jest traceback? | Zrzut stosu wywołań w momencie wyjątku; pokazuje, gdzie błąd powstał i jak tam dotarliśmy. |
| Dlaczego `return` w `finally` jest zły? | Połyka wyjątek; program wygląda na sukces. |
| Co to jest deskryptor pliku? | Liczba całkowita identyfikująca otwarty zasób w systemie; `close()` go zwalnia. |
| Co to jest MRO? | Kolejność rozwiązywania metod w dziedziczeniu; `super()` idzie do następnej klasy w MRO. |
| Po co type hints? | Dokumentują kontrakt i pozwalają `mypy` złapać błędy przed uruchomieniem. |
| Co robi `mypy --strict`? | Włącza dodatkowe kontrole, np. `no-untyped-call`; może zgłosić więcej niż domyślny `mypy`. |
| Co powiedzieć, gdy nie wiesz? | „Nie jestem pewien, sprawdzę na żywo” — i uruchom kod; 42 karze blef, nie sprawdzenie. |

---

# Plan przygotowania

## Wersja 3 godziny

1. **60 min:** przeczytaj karty 60 sekund dla P01–P04 i uruchom każdy
   plik, przewidując output przed uruchomieniem.
2. **40 min:** zrób po 2 zadania „na żywo” z każdego modułu.
3. **40 min:** odpowiedz na pytania z tabel bez zaglądania; te, których
   nie umiesz, zapisz i wróć.
4. **20 min:** `flake8`/`mypy`/`mypy --strict` i końcowa checklista.

## Wersja 45 minut

1. **15 min:** P02 — `finally`, dziedziczenie wyjątków, celowy `mypy`.
2. **10 min:** P01 — `super`, `_` vs `__`, `Stats`.
3. **10 min:** P03 — `argv`, set/dict, generator.
4. **10 min:** P04 — `open`/`close`, `finally` vs `with`, `stderr`.

---

# Końcowa checklista

```bash
cd "Python Modules/P01"
flake8 --max-line-length=79 ex0 ex1 ex2 ex3 ex4 ex5 ex6
mypy ex0 ex1 ex2 ex3 ex4 ex5 ex6
mypy --strict ex0 ex1 ex2 ex3 ex4 ex5 ex6

cd "../P02"
flake8 --max-line-length=79 ex0 ex1 ex2 ex3 ex4
mypy ex0 ex1 ex2 ex3 ex4
mypy --strict ex0 ex1 ex2 ex3 ex4

cd "../P03"
flake8 --max-line-length=79 ex0 ex1 ex2 ex3 ex4 ex5 ex6
mypy ex0 ex1 ex2 ex3 ex4 ex5 ex6
mypy --strict ex0 ex1 ex2 ex3 ex4 ex5 ex6

cd "../P04"
flake8 --max-line-length=79 ex0 ex1 ex2 ex3
mypy ex0 ex1 ex2 ex3
mypy --strict ex0 ex1 ex2 ex3
```

Przed wejściem na obronę:

- [ ] umiem powiedzieć, czym różni się `except` od `finally`;
- [ ] umiem wyjaśnić, dlaczego `except GardenError` łapie podklasy;
- [ ] umiem pokazać, że `finally` działa przy `return`;
- [ ] umiem wyjaśnić `_height` vs `__height`;
- [ ] umiem wyjaśnić `super()` i MRO;
- [ ] umiem wyjaśnić `yield` vs `return`;
- [ ] umiem wyjaśnić `open()`/`close()`/`with`;
- [ ] umiem wyjaśnić `stdout` vs `stderr` i `flush`;
- [ ] wiem, że twarde poprawki w P02, P03 i P04 są już zastosowane;
- [ ] wiem, że P01 nie ma twardych naruszeń;
- [ ] mam otwarty terminal i umiem uruchomić każdy plik.

P05/P06: brak kodu w repo, więc nie ma czego bronić na podstawie
plików. Gdy powstaną, przygotujemy analogiczną kartę.
