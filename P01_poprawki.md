# P01 — kontrakt, stan faktyczny i co ewentualnie poprawić

Ten plik jest notatką do samodzielnego przepisania. Nie zmienia kodu.

Wnioski na start: **P01 nie ma twardych naruszeń kontraktu.** Wszystkie
pliki przechodzą `flake8`, `mypy` i `mypy --strict`, uruchamiają się bez
błędu, a output ex1–ex6 zgadza się z PDF-em. Są tylko dwie rzeczy
opcjonalne: pusta linia w ex0 i shebang, o który eval może poprosić na
żywo.

Zasada: **kontrakt z PDF-a > działanie kodu > wygoda i upiększenia.**

---

## 1. Kontrakt P01

Źródło: `P01new.pdf`, rozdziały V–XI.

| Ex | Plik | Authorized | Wymagane API | Output / wymagania |
|---|---|---|---|---|
| 0 | `ex0/ft_garden_intro.py` | `print()` | `if __name__ == "__main__"`, zmienne `name`, `height`, `age` | `=== Welcome to My Garden ===`, `Plant: Rose`, `Height: 25cm`, `Age: 30 days`, `=== End of Program ===`; PDF mówi, że **nie ma strict output check** |
| 1 | `ex1/ft_garden_data.py` | `print()` | klasa `Plant`, `show()` | co najmniej 3 rośliny; `Rose: 25cm, 30 days old` itd. |
| 2 | `ex2/ft_plant_growth.py` | `print()`, `range()`, `round()` | `Plant`, `grow()`, `age()`, `show()` | tydzień wzrostu; `25.8cm`, `26.6cm`, ..., `Growth this week: 5.6cm` |
| 3 | `ex3/ft_plant_factory.py` | `print()`, `range()`, `round()` | konstruktor z danymi początkowymi, `show()` | co najmniej 5 roślin; `Created: Rose: 25.0cm...` |
| 4 | `ex4/ft_garden_security.py` | `print()`, `range()`, `round()` | `set_height()`, `set_age()`, `get_height()`, `get_age()`, `show()` | walidacja ujemnych wartości; atrybuty „protected” `_height`, `_age`; komunikaty błędów |
| 5 | `ex5/ft_plant_types.py` | `super()`, `print()`, `range()`, `round()` | `Flower`, `Tree`, `Vegetable`; `bloom()`, `produce_shade()`, `show()` | dziedziczenie i `super()`; output ma **jedną wiodącą spację** przed ` Color:`, ` Harvest season:`, ` Nutritional value:` |
| 6 | `ex6/ft_garden_analytics.py` | `super()`, `print()`, `range()`, `round()`, `staticmethod()`, `classmethod()` | `@staticmethod is_older_than_year()`, `@classmethod create_anonymous()`, `Seed(Flower)`, zagnieżdżona klasa `Stats` | statystyki `grow/age/show`, `Tree.Stats` z licznikiem `shade`, funkcja poza klasą; output ` 0 shade` z wiodącą spacją |

Ważne:

- Od ex1 wymagane są klasy. `class` i `def` to słowa kluczowe — nie muszą
  być w `Authorized`.
- `capitalize()` jest dozwolone, mimo że nie ma go w `Authorized` — PDF
  mówi o tym wprost.
- P01 nie ma `with`; to nie ten projekt.
- P01 nie ma wymogu `float()` ani `int()` w `Authorized`; zamiast tego
  można używać `round()` i formatowania `:.1f`.

---

## 2. Stan faktyczny

Komendy:

```bash
cd "Python Modules/P01"
flake8 --max-line-length=79 ex0 ex1 ex2 ex3 ex4 ex5 ex6
mypy ex0 ex1 ex2 ex3 ex4 ex5 ex6
mypy --strict ex0 ex1 ex2 ex3 ex4 ex5 ex6
for f in ex0/ft_garden_intro.py \
         ex1/ft_garden_data.py \
         ex2/ft_plant_growth.py \
         ex3/ft_plant_factory.py \
         ex4/ft_garden_security.py \
         ex5/ft_plant_types.py \
         ex6/ft_garden_analytics.py; do
    echo "===== $f"
    python3 "$f"
done
```

Wyniki:

- `flake8` — **0 błędów**.
- `mypy` — **0 błędów**.
- `mypy --strict` — **0 błędów**.
- Wszystkie pliki kończą się kodem `0`.

Output:

- ex1 — **1:1** z PDF-em.
- ex2 — **1:1**: `25.8`, `26.6`, ..., `30.6`, `5.6cm`.
- ex3 — **1:1**: pięć roślin, `25.0`, `200.0`, itd.
- ex4 — **1:1**: walidacja, komunikaty, `Current state: Rose: 25.0cm...`.
- ex5 — **1:1**: wiodące spacje, `Nutritional value: 20`.
- ex6 — **1:1**: statystyki, `0 shade`, `1 shade`, `Seeds: 0/42`, `Anonymous`.
- ex0 — jedyna różnica: brak pustej linii przed `=== End of Program ===`.

---

## 3. Twarde naruszenia

**Brak.**

Dlaczego to ważne: nie ma tu czego „naprawiać” tylko dlatego, że da się
napisać inaczej. Kod spełnia `Authorized`, ma wymagane metody, przechodzi
lintery i daje poprawne wyniki. Zmiany w ex1–ex6 zwiększyłyby tylko
ryzyko regresji.

---

## 4. Opcjonalne poprawki

### 4.1. Pusta linia w ex0

PDF pokazuje:

```text
Age: 30 days

=== End of Program ===
```

Obecny output:

```text
Age: 30 days
=== End of Program ===
```

PDF wprost mówi: *„Mimic the output display below; there will not be a
strict output check during the evaluation.”* To znaczy, że brak pustej
linii **nie jest twardym naruszeniem**. Jeśli chcesz mieć 1:1, zmień:

```python
print("=== End of Program ===")
```

na:

```python
print("\n=== End of Program ===")
```

albo dodaj osobne `print()` przed tą linią. Mechanizm: `print()` dopisuje
`\n` na końcu, a `\n` na początku stringa tworzy pustą linię przed
tekstem. Nie ma to wpływu na zmienne ani na `if __name__`.

### 4.2. Shebang pod eval

PDF zapowiada, że recenzent poprosi Cię **na żywo** o dodanie shebanga.
Nie jest to wymóg istniejącego pliku, ale dobra przygotowawcza zmiana.

Pierwsza linia:

```python
#!/usr/bin/env python3
```

Dlaczego `env`:

- `#!/usr/bin/python3` wskazuje konkretną ścieżkę; na innej maszynie
  może jej nie być;
- `#!/usr/bin/env python3` prosi system o znalezienie `python3` w `PATH`;
- jądro systemu czyta pierwsze dwa bajty `#!`, a resztę linii traktuje
  jako interpreter.

Żeby uruchomić bez `python3`:

```bash
chmod +x ft_garden_intro.py
./ft_garden_intro.py
```

To nie zmienia zachowania kodu; zmienia tylko sposób uruchamiania.

---

## 5. Mechanizmy pod obronę

### 5.1. `if __name__ == "__main__"`

Każdy moduł ma `__name__`:

- uruchomiony bezpośrednio → `"__main__"`;
- zaimportowany → nazwa modułu, np. `"ft_garden_intro"`.

Bez tego `if` import pliku od razu wykonałby cały kod testowy i
zaśmiecił output. To jest odpowiedź na pytanie z PDF-a: „why is this
important?”.

### 5.2. Klasa, instancja, `self`

`class Plant:` to przepis. `Plant("Rose", 25, 30)`:

1. tworzy nowy, pusty obiekt;
2. wywołuje `__init__` z tym obiektem jako `self`;
3. `self.name = name` zapisuje atrybut w **tym** obiekcie.

`rose.name` i `cactus.name` to różne miejsca w pamięci, mimo że pochodzą
z tej samej klasy. `self` jest jawnym pierwszym argumentem, bo Python nie
ukrywa go tak jak Java/C++.

### 5.3. Enkapsulacja w ex4

`self._height` z jednym podkreślnikiem to **konwencja**, nie techniczna
blokada. Python nadal pozwoli napisać `rose._height = -999`. Ale:

- `_` mówi: „to wnętrze klasy, użyj getterów/setterów”;
- walidacja jest w jednym miejscu (`set_height`);
- konstruktor woła `self.set_height(height)`, więc nawet dane z
  konstruktora przechodzą przez walidację.

`__height` (dwa podkreślniki) to name mangling; PDF wyraźnie prosi o
konwencję `_`, nie o mangling.

Drobny niuans w `ex4`: `rose.set_height(25)` przekazuje `int`, więc
`f"Height updated: {rose.get_height()}cm"` wypisuje `25cm` (zgodnie z PDF).
Gdybyś przekazał `25.0`, wypisałoby `25.0cm` — wtedy do formatu bez ułamka
służy `round(rose.get_height())` (dozwolone w `Authorized`).

### 5.4. `grow()` i `age()` w ex2

`grow()` zmienia wysokość, `age()` zwiększa liczbę dni. To są metody
mutujące stan obiektu — nie zwracają nowej rośliny, tylko zmieniają
`self`. Dlatego po wywołaniu `rose.show()` widzisz nowe wartości.

`grow(0.8)` siedem razy daje `25.0 + 7 * 0.8 = 30.6`, a `growth` liczone
jako różnica `30.6 - 25.0 = 5.6`. Nie wpisuj `5.6` na sztywno; liczba ma
wynikać ze stanu.

### 5.5. Dziedziczenie, `super()` i MRO

`class Flower(Plant)` oznacza, że `Flower` dziedziczy `name`, `_height`,
`_age` i `show()`. `super().__init__(name, height, age)` woła
`Plant.__init__` — bez tego `_height` i `_age` nie powstałyby.

`super().show()` w `Flower.show()` woła wersję z `Plant`, a potem dodaje
`Color:` i informację o kwitnieniu. To jest reuse kodu, nie duplikacja.

Kolejność szukania metod to MRO: `Flower → Plant → object`.

### 5.6. `@staticmethod`, `@classmethod`, `Stats`

- `@staticmethod` nie dostaje ani `self`, ani `cls` — `is_older_than_year(age)`
  potrzebuje tylko liczby.
- `@classmethod` dostaje `cls`; `create_anonymous()` woła `cls(...)`, więc
  działa polimorficznie dla podklas o zgodnej sygnaturze `__init__`.
  Dokładnie: `create_anonymous()` wykonuje
  `cls("Unknown plant", 0.0, 0)` — **trzy** argumenty. `Plant.__init__`
  przyjmuje `(name, height, age)`, więc `Plant.create_anonymous()` działa.
  `Flower.__init__` wymaga **czterech** argumentów
  `(name, height, age, color)`, więc `Flower.create_anonymous()` rzuca
  `TypeError: Flower.__init__() missing 1 required positional argument:
  'color'`. Naprawa na żywo: nadpisz `create_anonymous` w `Flower` albo
  dodaj `color: str = "unknown"`; wtedy `cls(...)` zwróci instancję
  `Flower`. To jest świetny przykład ograniczenia dziedziczonego
  `@classmethod`, który warto umieć wyjaśnić.
- `Stats` jest klasą zagnieżdżoną w `Plant`. `Tree.Stats(Plant.Stats)`
  dziedziczy liczniki i dodaje `shade`.
- `self.Stats()` w `Plant.__init__` jest polimorficzne: dla `Tree`
  znajduje `Tree.Stats`, więc drzewo od razu dostaje właściwy typ
  statystyk.

### 5.7. Dlaczego `grow()` nie zwiększa `nutritional_value`

W ex5 `Vegetable.age()` zwiększa `nutritional_value`, a `grow()` nie.
PDF pokazuje po 20 iteracjach `grow(2.1)` + `age()` wynik `20`, nie `40`.
Gdyby obie metody zwiększały licznik, dostałbyś `40` i output przestałby
się zgadzać. To jest świadoma decyzja, nie brak.

---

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

Oczekiwane:

- `flake8` — pusto.
- `mypy` — pusto.
- `mypy --strict` — pusto.
- ex2 — `Growth this week: 5.6cm`.
- ex4 — `Height updated: 25cm`, `Current state: Rose: 25.0cm, 30 days old`.
- ex5 — ` Color: red` z wiodącą spacją, `Nutritional value: 20`.
- ex6 — `Stats: 1 grow, 0 age, 2 show`, ` 1 shade`, `Seeds: 42`.

---

## 7. Ściąga na obronę

1. **Po co `if __name__ == "__main__"`?**
   Żeby kod testowy nie wykonywał się przy imporcie; `__name__` jest
   `"__main__"` tylko przy bezpośrednim uruchomieniu.

2. **Czym różni się klasa od instancji?**
   Klasa to definicja/przepis; instancja to konkretny obiekt z własnymi
   atrybutami. `self` wskazuje tę instancję.

3. **Dlaczego `_height`, a nie `__height`?**
   PDF prosi o konwencję „protected” z jednym podkreślnikiem. Dwa
   podkreślniki uruchamiają name mangling, którego tu nie chcemy.

4. **Po co `super().__init__`?**
   Żeby zainicjalizować część wspólną z klasy bazowej bez kopiowania
   kodu. `super()` idzie w górę MRO.

5. **Dlaczego `grow()` nie zwiększa nutritional value?**
   Bo PDF oczekuje `20` po 20 iteracjach `grow()` + `age()`; licznik
   zwiększa tylko `age()`. Inaczej dostałbyś `40`.

6. **Po co shebang?**
   Żeby system wiedział, jak uruchomić plik bez `python3`; `env` szuka
   interpretera w `PATH`.

---

## 8. Minimalna lista zmian

Twarde: **brak**.

Opcjonalne:

```text
ex0/ft_garden_intro.py
  - print("=== End of Program ===")
  + print("\n=== End of Program ===")

  (opcjonalnie, pod eval)
  + #!/usr/bin/env python3        # pierwsza linia pliku
  + chmod +x ft_garden_intro.py
```

Nie ruszaj ex1–ex6. Ich output jest już zgodny z PDF-em, a `flake8` i
`mypy --strict` są czyste.
