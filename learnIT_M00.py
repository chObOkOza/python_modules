# =============================================================================
# learnIT_M00 — Growing Code: Python Fundamentals (PDF v3.0)
# =============================================================================
# ⚠️ UWAGA: To jest wersja z PDF-a (v3.0). Różni się od starego .txt (v2.0)!
#   RÓŻNICE vs stary .txt:
#     - NOWE ex1: Garden Name (ft_garden_name)
#     - Przesunięcie: ex1→ex2, ex2→ex3, ..., ex5→ex6, ex6→ex7
#     - Stare ex6 (Garden Summary) WYRZUCONE
#   UŻYWAJ TEGO PLIKU — jest zgodny z aktualnym PDF-em!
#
# Temat: Podstawy Pythona — print, input, zmienne, if/else, pętle, rekurencja,
#        stringi, type hints.
#
# Jak używać tego pliku:
#   1. Przeczytaj cały plik (jest krótki).
#   2. Każde ćwiczenie ma: CO ROBIMY, KLUCZOWY KONCEPT, JAK TO ZROBIĆ.
#   3. Skopiuj kod do swojego pliku i przetestuj.
#   4. Na ewaluacji musisz rozumieć KAŻDĄ linię — tłumacz sobie na głos.
#
# WAŻNE: W M00 każdy plik = JEDNA funkcja. Żadnych if __name__ == "__main__".
#         Funkcja robi input() i print() bezpośrednio.
#         Nazwy funkcji MUSZĄ być dokładne. flake8 MUSI przechodzić.
#         ŻADNEGO kodu poza funkcją.
# =============================================================================


# =============================================================================
# OGÓLNE ZASADY M00
# =============================================================================
# - Python 3.10+, flake8
# - Każdy plik = jedna funkcja (np. ft_hello_garden.py)
# - Funkcja sama robi input() i print() — nie zwraca wartości
# - Nazwa pliku = nazwa_funkcji.py (np. ft_plot_area.py → def ft_plot_area():)
# - Nie piszemy if __name__ == "__main__" (to od M01)
# - Typy opcjonalne, ale w ex7 są wymagane
# =============================================================================


# =============================================================================
# EX0 — Hello Garden (print)
# =============================================================================
# CO: Wyświetl "Hello, Garden Community!"
# KONCEPT: Funkcje, print()
# PLIK: ex0/ft_hello_garden.py
# AUTORYZOWANE: print()
#
# SKŁADNIA:
#   def nazwa_funkcji():
#       print("tekst")
#
# PITFALL: Nie zapomnij dwukropka po def i wcięcia (4 spacje).

# --- ROZWIĄZANIE (wstaw do ex0/ft_hello_garden.py) ---
def ft_hello_garden():
    """Display welcome message to the garden community."""
    print("Hello, Garden Community!")


# =============================================================================
# EX1 — Garden Name (input, print)  ★ NOWE w PDF v3.0! ★
# =============================================================================
# CO: Zapytaj o nazwę ogrodu. Wyświetl ją + STAŁY status "Growing well!".
# KONCEPT: input() + print(). Proste, ale to nowe ćwiczenie w PDF v3.0.
# PLIK: ex1/ft_garden_name.py
# AUTORYZOWANE: input(), print()
#
# UWAGA: Status "Growing well!" jest NA SZTYWNO (hardcoded).
#         Nie pobierasz liczby roślin — tylko nazwę.

# --- ROZWIĄZANIE (wstaw do ex1/ft_garden_name.py) ---
def ft_garden_name():
    """Ask for garden name and display it with a fixed status."""
    name = input("Enter garden name: ")
    print(f"Garden: {name}")
    print("Status: Growing well!")


# =============================================================================
# EX2 — Garden Plot Area (input, int, zmienne)
# =============================================================================
# CO: Zapytaj o length i width, oblicz i wyświetl pole (length * width).
# KONCEPT: input() zwraca ZAWSZE string → trzeba int() żeby zrobić liczbę.
# PLIK: ex2/ft_plot_area.py
# AUTORYZOWANE: input(), int(), print()
#
# WAŻNE: input("Enter length: ") — tekst w nawiasie to prompt dla usera.
#         int("5") → 5  (konwersja string → liczba)

# --- ROZWIĄZANIE (wstaw do ex2/ft_plot_area.py) ---
def ft_plot_area():
    """Ask for length and width, calculate and display the area."""
    length = int(input("Enter length: "))
    width = int(input("Enter width: "))
    area = length * width
    print(f"Plot area: {area}")


# =============================================================================
# EX3 — Harvest Total (sumowanie, input × 3)
# =============================================================================
# CO: 3 dni zbiorów, podajesz wagę każdego dnia, wyświetlasz sumę.
# KONCEPT: Akumulacja — dodajesz do zmiennej.
# PLIK: ex3/ft_harvest_total.py
# AUTORYZOWANE: input(), int(), print()
#
# PATTERN:
#   total = 0           # start od zera
#   total += day1       # dodaj dzień 1
#   total += day2       # dodaj dzień 2
#   total += day3       # dodaj dzień 3

# --- ROZWIĄZANIE (wstaw do ex3/ft_harvest_total.py) ---
def ft_harvest_total():
    """Ask for 3 days of harvest weight and display the total."""
    day1 = int(input("Day 1 harvest: "))
    day2 = int(input("Day 2 harvest: "))
    day3 = int(input("Day 3 harvest: "))
    total = day1 + day2 + day3
    print(f"Total harvest: {total}")


# =============================================================================
# EX4 — Plant Age Check (if/else, porównania)
# =============================================================================
# CO: Podajesz wiek rośliny, jeśli > 60 dni → "ready to harvest",
#     w przeciwnym razie → "needs more time to grow".
# KONCEPT: if warunek: ... else: ... (gałąź warunkowa)
# PLIK: ex4/ft_plant_age.py
# AUTORYZOWANE: input(), int(), print()
#
# SKŁADNIA:
#   if warunek:
#       print("coś")       # wykonuje się gdy warunek = True
#   else:
#       print("coś innego") # wykonuje się gdy warunek = False
#
# OPERATORY PORÓWNANIA: > < >= <= == !=

# --- ROZWIĄZANIE (wstaw do ex4/ft_plant_age.py) ---
def ft_plant_age():
    """Ask for plant age and tell if it's ready to harvest (>60 days)."""
    age = int(input("Enter plant age in days: "))
    if age > 60:
        print("Plant is ready to harvest!")
    else:
        print("Plant needs more time to grow.")


# =============================================================================
# EX5 — Water Reminder (if/elif/else — więcej gałęzi)
# =============================================================================
# CO: Podajesz dni od ostatniego podlania.
#     >2 → "Water the plants!", <=2 → "Plants are fine"
# KONCEPT: Prosty warunek if/else.
# PLIK: ex5/ft_water_reminder.py
# AUTORYZOWANE: input(), int(), print()

# --- ROZWIĄZANIE (wstaw do ex5/ft_water_reminder.py) ---
def ft_water_reminder():
    """Ask for days since last watering and give advice."""
    days = int(input("Days since last watering: "))
    if days > 2:
        print("Water the plants!")
    else:
        print("Plants are fine")


# =============================================================================
# EX6 — Count to Harvest (pętla for + rekurencja)
# =============================================================================
# CO: Dwie funkcje liczące od 1 do N. Iteracyjna (pętla) i rekurencyjna.
# KONCEPT:
#   - Iteracja: for i in range(1, n+1): — powtarzaj n razy
#   - Rekurencja: funkcja woła samą siebie z mniejszym argumentem
# PLIKI: ex6/ft_count_harvest_iterative.py + ex6/ft_count_harvest_recursive.py
# AUTORYZOWANE: input(), int(), print(), range()
#
# WAŻNE:
#   range(1, n+1) → daje liczby 1, 2, 3, ..., n (górna granica NIE wchodzi!)
#   Rekurencja: potrzebujesz WARUNKU STOPU (base case) żeby nie lecieć w ∞.
#               Tutaj: jeśli n == 0 → stop (albo liczymy od 1 w górę).
#
# DWA PODEJŚCIA DO REKURENCJI:
#   A) "Odliczanie w dół": wypisz n, potem wołaj dla n-1 (łatwiejsze)
#      Problem: kolejność będzie odwrotna (n, n-1, ..., 1)
#      Rozwiązanie: najpierw rekurencja, potem print — to da 1, 2, ..., n
#   B) "Z helperem": funkcja pomocnicza z dodatkowym parametrem
#      def helper(current, max): print current, helper(current+1, max)

# --- ROZWIĄZANIE ITERACYJNE (wstaw do ex6/ft_count_harvest_iterative.py) ---
def ft_count_harvest_iterative():
    """Count from 1 to given number using a loop."""
    days = int(input("Days until harvest: "))
    for i in range(1, days + 1):      # range(1, n+1) = 1,2,3,...,n
        print(f"Day {i}")
    print("Harvest time!")


# --- ROZWIĄZANIE REKURENCYJNE (wstaw do ex6/ft_count_harvest_recursive.py) ---
# KONCEPT REKURENCJI:
#   1. Warunek stopu (base case) — kiedy przestać?
#   2. Wywołanie rekurencyjne — funkcja woła samą siebie z MNIEJSZYM problemem.
#
# WIZUALIZACJA DLA ft_count_harvest_recursive() z input=3:
#   count_down(3) → count_down(2) → count_down(1) → count_down(0) → return
#                   potem printy "wracają": Day 1, Day 2, Day 3, Harvest time!
#
# CZEMU print PO rekurencji? Bo chcemy 1,2,3 a nie 3,2,1.
# Stos wywołań: [count(3), count(2), count(1), count(0)]
# Przy powrocie: print 1, print 2, print 3.

def ft_count_harvest_recursive():
    """Count from 1 to given number using recursion."""
    days = int(input("Days until harvest: "))

    def count_down(n):
        """Recursive helper: prints days from 1 to n."""
        if n == 0:                      # WARUNEK STOPU
            return
        count_down(n - 1)               # REKURENCJA (najpierw schodzimy w dół)
        print(f"Day {n}")               # PRINT przy powrocie → kolejność 1,2,3

    count_down(days)
    print("Harvest time!")


# =============================================================================
# =============================================================================
# EX7 — Seed Inventory (type hints, string methods)
# =============================================================================
# CO: Funkcja z type hints. Przyjmuje seed_type, quantity, unit.
#     Wyświetla sformatowany tekst. Pierwsza litera nazwy = wielka.
#     Obsługuje units: "packets", "grams", "area". Inne → "Unknown unit type".
# KONCEPT:
#   - Type hints: def f(x: int, y: str) -> None: (Python ich nie sprawdza!)
#   - String capitalization: .capitalize() → "tomato" → "Tomato"
#   - Słownik do mapowania unit → opis
# PLIK: ex7/ft_seed_inventory.py
# AUTORYZOWANE: print()
#
# TYPE HINTS — co oznaczają:
#   seed_type: str    → parametr ma być stringiem
#   quantity: int     → parametr ma być intem
#   -> None           → funkcja nic nie zwraca (printuje)

# --- ROZWIĄZANIE (wstaw do ex7/ft_seed_inventory.py) ---
def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    """Display seed inventory information with proper formatting."""
    # Mapa: unit → tekst do wyświetlenia
    unit_messages = {
        "packets": f"{quantity} packets available",
        "grams": f"{quantity} grams total",
        "area": f"covers {quantity} square meters",
    }

    # Pobierz komunikat dla danego unit. Jeśli nie ma → "Unknown unit type"
    message = unit_messages.get(unit, "Unknown unit type")

    # Pierwsza litera duża (.capitalize() robi "tomato" → "Tomato")
    name = seed_type.capitalize()

    print(f"{name} seeds: {message}")


# =============================================================================
# ŚCIĄGA Z M00 — Python Basics
# =============================================================================
#
# ZMIENNE I TYPY:
#   x = 5               # int
#   y = 3.14            # float
#   name = "Hello"      # str
#   is_ready = True     # bool
#
# INPUT/OUTPUT:
#   name = input("Prompt: ")       # zawsze zwraca string!
#   age = int(input("Age: "))      # konwersja na int
#   print(f"Hello {name}")         # f-string
#
# WARUNKI:
#   if x > 0:
#       print("dodatnia")
#   elif x < 0:
#       print("ujemna")
#   else:
#       print("zero")
#
# PĘTLE:
#   for i in range(5):        # 0, 1, 2, 3, 4
#   for i in range(1, 6):     # 1, 2, 3, 4, 5
#   while warunek:            # powtarzaj dopóki warunek True
#
# FUNKCJE:
#   def nazwa():
#       """docstring"""
#       # kod
#
# REKURENCJA:
#   def count(n):
#       if n == 0:            # base case = warunek stopu
#           return
#       count(n - 1)          # rekurencyjne wywołanie (mniejszy problem!)
#       print(n)              # wykonuje się po powrocie z rekurencji
#
# =============================================================================
# RESOURCES:
#   - Python docs: https://docs.python.org/3/tutorial/
#   - Real Python basics: https://realpython.com/python-first-steps/
#   - f-strings: https://realpython.com/python-f-strings/
#   - Recursion visualizer: https://pythontutor.com/
#   - 42 flake8 rules: pip install flake8 && flake8 your_file.py
# =============================================================================
