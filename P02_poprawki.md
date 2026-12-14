# P02 — co poprawić, dlaczego i jak to sprawdzić

Ten plik jest notatką do **samodzielnego przepisania**. Opisane niżej
poprawki są już zastosowane w kodzie repo; sekcje pokazują, co było
zmienione i dlaczego. Po każdej zmianie uruchamiaj testy z sekcji
„Weryfikacja”, zamiast wpisywać wszystko naraz.

Zasada nadrzędna:

**kontrakt z PDF-a > działanie kodu > wygoda i upiększenia**

Jeśli PDF czegoś wymaga, to jest ważniejsze niż to, że kod „ładniej wygląda”.
Jeśli PDF czegoś nie wymaga, nie dokładaj tego bez powodu — każde dodatkowe
zachowanie trzeba potem umieć obronić.

---

## 1. Kontrakt P02

Źródło: `P02new.pdf`, rozdziały V–IX.

| Ex | Plik | Authorized | Wymagane API | Output / celowe błędy |
|---|---|---|---|---|
| 0 | `ex0/ft_first_exception.py` | `int()`, `print()` | `input_temperature(temp_str: str) -> int`, `test_temperature() -> None` | nagłówek `=== Garden Temperature ===`, testy `"25"` i `"abc"`, komunikat `Caught input_temperature error: ...`, na końcu `All tests completed - program didn't crash!` |
| 1 | `ex1/ft_raise_exception.py` | `int()`, `print()` | jak wyżej, ale `input_temperature()` waliduje zakres | 0–40 **włącznie**; testy `"25"`, `"abc"`, `"100"`, `"-50"`; dokładne komunikaty o zbyt zimno/gorąco |
| 2 | `ex2/ft_different_errors.py` | `print()`, `open()`, `int()` | `garden_operations(operation_number: int) -> None`, `test_error_types() -> None` | operacje 0–3 rzucają `ValueError`, `ZeroDivisionError`, `FileNotFoundError`, `TypeError`; inne wartości „simply return”; łapanie osobno i razem; **zakaz `type()`**; **celowy błąd `mypy`** na `"abc" + 5` |
| 3 | `ex3/ft_custom_errors.py` | `print()` | `GardenError(Exception)`, `PlantError(GardenError)`, `WaterError(GardenError)` | domyślne komunikaty; `except GardenError` łapie oba podtypy; output z pustymi liniami jak w PDF |
| 4 | `ex4/ft_finally_block.py` | `print()`, `str.capitalize()` | `water_plant(plant_name: str) -> None`, `test_watering_system() -> None` | sukces dla nazwy w formacie capitalized (pierwsza wielka, reszta małe); `PlantError` z ex3; `try/except/finally`; przy błędzie powrót do `main`; `finally` zawsze zamyka system |

Ważne:

- `try`, `except`, `finally`, `raise` to słowa kluczowe — nie muszą być w
  `Authorized`.
- `range()` i `super()` to **wywołania wbudowanych obiektów** (`range` jest
  typem, `super` typem/funkcją), a nie słowa kluczowe.
  Listy `Authorized` są ustalane per ćwiczenie.
- W P02 **nie ma `with`**. To reguła z P04. P02 nie robi I/O.
- Błąd `mypy` w ex2 jest celowy. PDF mówi: „That’s its job! So, to test this
  exception, we need to keep this error on purpose.”

---

## 2. Stan faktyczny

Sprawdzone komendami:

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

Wyniki:

- `flake8` — **0 błędów**.
- `mypy` — **1 błąd**: `ex2/ft_different_errors.py:9`, celowy `str + int`.
- `mypy --strict` — **2 błędy**: ten sam celowy błąd oraz
  `ex3/ft_custom_errors.py:49` (`no-untyped-call` przez lambdę).
- Wszystkie pliki uruchamiają się i kończą kodem `0`.

Output względem PDF-a:

- ex0 — **1:1**.
- ex1 — **1:1**.
- ex2 — część 0–4 poprawna, ale po niej jest dodatkowy blok
  `Catching two error types in one except..`.
- ex3 — **1:1**; brak `super()` (zostaje tylko opcjonalny błąd
  `mypy --strict` z lambdy). Sposób ustawiania komunikatu wyjaśnia sekcja 5.
- ex4 — **1:1**: `Watering Tomato: [OK]` (literówka poprawiona).

---

## 3. Czego nie ruszać

- **ex0 i ex1** — output jest zgodny z PDF-em. Nie usuwaj pustych linii;
  one są częścią przykładu.
- **ex2** — nie usuwaj `"abc" + 5`. Ten błąd ma zostać, bo demonstruje
  `TypeError`.
- **ex3** — hierarchia klas i output są dobre. Nie zmieniaj komunikatów.
- **ex4** — `finally`, `return` i kolejność `Closing watering system` są
  poprawne. Nie restrukturyzuj funkcji.
- Nie dodawaj `with` do P02 — to nie ten projekt.

---

## 4. Poprawka 1 (zastosowana): `ex2` — `range(5)` poza `Authorized`

### Objaw

W `ex2/ft_different_errors.py` było:

```python
for op in range(5):
```

Po poprawce jest `for op in [0, 1, 2, 3, 4]:`.

`range` nie występuje na liście `Authorized: print(), open(), int()`.

### Dlaczego to problem

`for` jest słowem kluczowym i nie wymaga autoryzacji. Ale `range(5)` to
wywołanie wbudowanego typu `range` (konstruktora zakresu). Runtimeowo wynik
jest identyczny:
`range` tworzy obiekt iterowalny, a `for` pobiera z niego 0, 1, 2, 3, 4.
Różnica jest w kontrakcie: recenzent może uznać to za użycie funkcji spoza
listy.

`range()` jest dozwolone w P01 (ex2–ex6), ale **nie w P02/ex2**. To pokazuje,
że listy są celowo różne dla każdego ćwiczenia.

### Co wpisano

Zamiast `range(5)` użyto literału listy:

```python
for op in [0, 1, 2, 3, 4]:
```

Dlaczego lista, a nie `while`:

- lista jest najkrótsza i od razu pokazuje 5 wartości;
- nie wywołuje żadnej funkcji;
- `for` dalej działa przez protokół iteracji, więc semantyka się nie zmienia;
- `while` też jest poprawne, ale wymaga ręcznego licznika i więcej linii.

### Dodatkowy niuans: komunikat sukcesu

Teraz `garden_operations(4)` wypisuje `Operation completed successfully`
w `else`. PDF mówi, że inne wartości „simply return”, czyli funkcja nie
powinna nic drukować. Output jest ten sam, ale semantycznie to funkcja
testowana decyduje o komunikacie.

Jeśli chcesz trzymać się literalnie PDF-a:

1. usuń `else: print("Operation completed successfully")` z
   `garden_operations`;
2. po wywołaniu `garden_operations(op)` w `try` dodaj
   `print("Operation completed successfully")`.

To nie jest blokujące, ale łatwe do obrony: funkcja tylko się kończy,
a test interpretuje jej zakończenie.

### Co z `mypy` w ex2

Masz dwie uczciwe opcje:

**A. Zostawić błąd.** `mypy` pokaże `str + int`. Na obronie mówisz:
„ten błąd jest celowy; PDF wymaga, żeby `TypeError` poleciał w runtime;
`mypy` słusznie go widzi i to jest część ćwiczenia”.

**B. Dodać precyzyjne wyciszenie.**

```python
_ = "abc" + 5  # type: ignore[operator]
```

Wtedy `mypy` jest czysty, ale musisz umieć powiedzieć, że komentarz ukrywa
konkretny błąd, a nie „naprawia” go. Nie używaj gołego
`# type: ignore` — kod `[operator]` zawęża wyciszenie do jednej operacji.

**Nie usuwaj faulty code** — bez niego nie ma `TypeError`.

### Dodatkowy blok `Catching two error types...`

To jest poza przykładem PDF-a, ale realizuje wymóg „catch multiple error
types with one try block”. Decyzja:

- jeśli eval porównuje output 1:1 — usuń blok;
- jeśli eval sprawdza wymóg „razem” — zostaw i umiej obronić.

Nie usuwaj go mechanicznie tylko dlatego, że nie ma go w przykładzie.

### Weryfikacja

```bash
cd "Python Modules/P02"
grep -n "range" ex2/ft_different_errors.py
python3 ex2/ft_different_errors.py
mypy ex2/ft_different_errors.py
```

Po poprawce `grep` nie powinien pokazać `range`, a output ma odpowiadać
PDF-owi (plus ewentualny blok „razem”, jeśli świadomie go zostawiasz).

---

## 5. Poprawka 2 (zastosowana): `ex3` — `super()` poza `Authorized`

### Objaw

W `ex3/ft_custom_errors.py` było trzykrotnie:

```python
super().__init__(message)
```

Po poprawce każde wywołanie wskazuje jawnie klasę bazową.
`Authorized` dla tego ćwiczenia to tylko `print()`.

### Dlaczego to problem

Zeroargumentowy `super()` nie jest słowem kluczowym. Korzysta z komórki
`__class__` i `self`, żeby znaleźć następną klasę w MRO:

- w `GardenError` → `Exception`;
- w `PlantError` → `GardenError`, a ta → `Exception`.

W tej hierarchii (bez wielodziedziczenia) bezargumentowy `super()` robi
dokładnie to samo, co jawne wywołanie klasy bazowej. Runtime się nie zmienia:
`Exception.__init__` ustawia `args`, więc `str(e)` i `print(e)` działają
identycznie.

Dlaczego mimo to poprawiać: P01/ex5 i ex6 **wprost** mają `super()` na liście
`Authorized`. To znaczy, że subject traktuje `super` jako funkcję wymagającą
autoryzacji. P02/ex3 nie ma go na liście, więc przy dosłownym czytaniu jest
to naruszenie — nawet jeśli kod działa.

### Co wpisano

W `GardenError`:

```python
class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        Exception.__init__(self, message)
```

W `PlantError`:

```python
class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        GardenError.__init__(self, message)
```

W `WaterError` analogicznie:

```python
GardenError.__init__(self, message)
```

Dlaczego to działa:

- `Exception.__init__(self, message)` ustawia `self.args = (message,)`;
- `GardenError.__init__(self, message)` robi to samo, bo sama wywołuje
  `Exception.__init__`;
- nie ma potrzeby `super()` w prostej, jednoklasowej hierarchii;
- `str(e)` nadal zwraca komunikat.

**Uwaga na `Authorized`:** `Exception.__init__`/`GardenError.__init__` to
jawne konstruktory wbudowanych typów wyjątków, a PDF pozwala używać
wbudowanych typów wyjątków. Jeśli recenzent czyta listę maksymalnie
dosłownie, umiej wyjaśnić, że bez tego nie ustawisz `args` ani domyślnego
komunikatu; alternatywą jest własny `__str__`/`args`, ale to więcej kodu.
Nie ukrywaj tego niuansu — to pytanie o granicę między `Authorized`
a konstrukcją samego wyjątku.

### Osobno: lambda i `mypy --strict`

W linii 47 masz:

```python
for func in [lambda: check_plant("tomato"), lambda: check_water(1)]:
```

To nie łamie domyślnego `mypy`. Łamie dopiero `mypy --strict`:
`Call to untyped function (unknown) in typed context`. Lambda nie ma
adnotacji typu, a `func()` jest wywołaniem w kontekście typowanym.

Dwie opcje:

**A. Zostawić, jeśli używasz tylko `mypy`.** PDF wymaga `mypy`, nie
`mypy --strict`. Output się nie zmienia.

**B. Zamienić na dwa jawne bloki, jeśli chcesz strict:**

```python
try:
    check_plant("tomato")
except GardenError as e:
    print(f"Caught GardenError: {e}")

try:
    check_water(1)
except GardenError as e:
    print(f"Caught GardenError: {e}")
```

To jest też łatwiejsze do wytłumaczenia na obronie: nie ma lambdy, nie ma
pytania „jaki typ ma `func`?”. Koszt: 8 linii zamiast 5.

### Weryfikacja

```bash
cd "Python Modules/P02"
grep -n "super" ex3/ft_custom_errors.py
python3 ex3/ft_custom_errors.py
mypy ex3/ft_custom_errors.py
mypy --strict ex3/ft_custom_errors.py
```

Po zmianie `grep` nie powinien pokazać `super`, output ma zostać 1:1,
a `mypy` — w zależności od decyzji o lambdzie — 0 lub 1 błąd strict.

---

## 6. Poprawka 3 (zastosowana): `ex4` — `Tomatio` w danych testowych

### Objaw

W `ex4/ft_finally_block.py` było:

```python
water_plant("Tomatio")
```

Output był:

```text
Watering Tomatio: [OK]
```

PDF ma `Watering Tomato: [OK]`; po poprawce dane testowe to
`water_plant("Tomato")`.

### Dlaczego to przechodzi przez walidator

`water_plant()` nie sprawdza, czy roślina istnieje. Sprawdza tylko:

```python
if plant_name != plant_name.capitalize():
```

`"Tomatio".capitalize()` zwraca `"Tomatio"` — pierwsza litera jest wielka,
a wszystkie pozostałe już małe — więc warunek jest fałszywy i funkcja
wypisuje sukces. To nie jest błąd logiki walidacji; walidator sprawdza
**format kapitalizacji** (pierwsza wielka, reszta mała), nie pisownię
nazwy. Dlatego `"TOMATO"` i `"ToMato"` zostałyby odrzucone.

Gdybyś chciał sprawdzać konkretne nazwy, musiałbyś dodać listę roślin —
ale PDF tego nie wymaga, a lista roślin nie jest w `Authorized`. Nie
komplikuj walidatora: popraw dane testowe.

### Co wpisano

```python
water_plant("Tomato")
```

Zero zmian w logice. `Tomatio` było tylko literówką w teście.

### Dlaczego `return` i `finally` już są dobre

W bloku `except` jest `return`, a w `finally` — `print("Closing...")`.
Mechanizm:

1. `PlantError` leci z `water_plant`;
2. `except` go łapie i wykonuje `return`;
3. zanim `return` faktycznie opuści funkcję, Python wykonuje `finally`;
4. dopiero potem sterowanie wraca do `main`, które drukuje
   `Cleanup always happens...`.

Dlatego `Closing watering system` pojawia się **przed** końcowym
komunikatem. To jest poprawne i nie trzeba tego zmieniać.

### Weryfikacja

```bash
cd "Python Modules/P02"
grep -n "Tomatio" ex4/ft_finally_block.py
python3 ex4/ft_finally_block.py
```

Po poprawce `grep` nic nie pokaże, a output ma mieć:

```text
Watering Tomato: [OK]
Watering Lettuce: [OK]
Watering Carrots: [OK]
...
Watering Tomato: [OK]
Caught PlantError: Invalid plant name to water: 'lettuce'
.. ending tests and returning to main
Closing watering system
Cleanup always happens, even with errors!
```

---

## 7. Kolejność pracy

Poprawki wykonano w tej kolejności:

1. **ex4 — `Tomatio` → `Tomato`** (jedna linia, od razu widoczny efekt).
2. **ex2 — `range` → lista** (jasne naruszenie `Authorized`).
3. **ex3 — `super()` → jawne klasy bazowe** (wymaga zrozumienia MRO).
4. **Decyzje:** `mypy` w ex2, lambda w ex3, dodatkowy blok w ex2.

Po każdym kroku uruchamiaj testy. Nie wpisuj wszystkich zmian naraz, bo
potem nie będziesz wiedział, która zmiana naprawiła output, a która go
zepsuła.

---

## 8. Weryfikacja końcowa

```bash
cd "Python Modules/P02"

flake8 --max-line-length=79 ex0 ex1 ex2 ex3 ex4
mypy ex0 ex1 ex2 ex3 ex4
mypy --strict ex0 ex1 ex2 ex3 ex4

for f in ex0/ft_first_exception.py \
         ex1/ft_raise_exception.py \
         ex2/ft_different_errors.py \
         ex3/ft_custom_errors.py \
         ex4/ft_finally_block.py; do
    echo "===== $f"
    python3 "$f"
done
```

Interpretacja:

- `flake8` — ma być pusto. Jeśli coś jest, to styl lub długość linii.
- `mypy` — 1 błąd w ex2 jest OK, jeśli świadomie zostawiasz celowy
  `TypeError`. Jeśli dodasz `# type: ignore[operator]`, ma być 0.
- `mypy --strict` — 0 tylko wtedy, gdy usuniesz lambdę w ex3 (i wyciszysz
  ex2). W przeciwnym razie nadal będzie `no-untyped-call`.
- Uruchomienie ex4 — musi być `Tomato`, nie `Tomatio`.
- Uruchomienie ex2 — musi mieć cztery różne wyjątki i sukces dla operacji 4.

Dodatkowo:

```bash
grep -RIn "range(5)\|Tomatio\|super()" ex0 ex1 ex2 ex3 ex4
```

Po poprawkach nie powinno być żadnego trafienia w tych miejscach.

---

## 9. Ściąga na obronę

1. **Dlaczego `range()` nie jest dozwolone w ex2?**
   Bo `range` to wbudowany typ (wywoływany jak funkcja), a `Authorized` zawiera tylko
   `print()`, `open()`, `int()`. `for` jest słowem kluczowym, więc lista
   `[0, 1, 2, 3, 4]` załatwia to bez wywołania spoza listy.

2. **Dlaczego `super()` nie jest dozwolone w ex3?**
   Bo `super` to wbudowany typ/klasa (wywoływana jak funkcja), nie słowo
   kluczowe, a P02/ex3 ma tylko `print()`. P01/ex5–ex6 wprost wymieniają
   `super()` — to dowód, że subject traktuje je jako coś do autoryzacji.

3. **Czym różni się `super().__init__` od `Exception.__init__(self, ...)`?**
   W tej hierarchii niczym funkcjonalnie. `super()` szuka następnej klasy
   w MRO; przy jednym dziedziczeniu to ta sama klasa, którą wpisujesz
   jawnie. `args` i `str(e)` działają identycznie.

4. **Dlaczego `Tomatio` przechodzi przez walidator?**
   Bo `str.capitalize()` zamienia pierwszą literę na wielką, **a wszystkie
   pozostałe na małe**. `"Tomatio"` już spełnia ten format (`"Tomatio" ==
   "Tomatio".capitalize()`), więc walidator uznaje je za poprawne (za to
   `"TOMATO"` czy `"ToMato"` zostałyby odrzucone). To błąd danych
   testowych, nie logiki walidacji.

5. **Dlaczego `finally` wykonuje się przy `return`?**
   Bo `return` nie opuszcza funkcji natychmiast — najpierw Python wykonuje
   `finally`, a dopiero potem przekazuje sterowanie do `main`. Dlatego
   `Closing watering system` jest przed `Cleanup always happens...`.

6. **Dlaczego w P02 nie ma `with`?**
   Bo P02 nie otwiera plików. `with` jest tematem P04/ex3, nie tego
   projektu. Dodanie go tutaj niczego nie spełnia.

---

## 10. Zmiany zastosowane w repo

Bez kopiowania całych plików — tylko to, co naprawdę się zmieniło.
To **szkic pojęciowy**, nie patch do `git apply`; szczególnie fragment
o „simply return” pokazuje ideę przeniesienia `print` do testu, a nie
gotowe wcięcia.

```text
ex2/ft_different_errors.py
  - for op in range(5):
  + for op in [0, 1, 2, 3, 4]:

  (opcjonalnie, jeśli chcesz czysty mypy)
  - _ = "abc" + 5
  + _ = "abc" + 5  # type: ignore[operator]

  (opcjonalnie, jeśli chcesz literalnie „simply return”)
  - else:
  -     print("Operation completed successfully")
  + (po wywołaniu w teście)
  + print("Operation completed successfully")


ex3/ft_custom_errors.py
  - super().__init__(message)
  + Exception.__init__(self, message)          # w GardenError
  + GardenError.__init__(self, message)        # w PlantError i WaterError

  (opcjonalnie, jeśli używasz mypy --strict)
  - for func in [lambda: check_plant("tomato"), lambda: check_water(1)]:
  -     ...
  + dwa jawne try/except z check_plant() i check_water()


ex4/ft_finally_block.py
  - water_plant("Tomatio")
  + water_plant("Tomato")
```

To wszystko. Po tym P02 powinien być zgodny z kontraktem, a Ty powinieneś
umieć obronić każdą z tych trzech decyzji bez zaglądania do notatek.
