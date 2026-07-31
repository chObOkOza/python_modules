# =============================================================================
# learnIT_M03 — Data Quest: Python Collections (PDF v3.0)
# =============================================================================
# Temat: listy, tuple, sety, słowniki, generatory, comprehensions.
#        Każda struktura ma swoją "supermoc" — poznaj je wszystkie.
#
# To najdłuższy i najważniejszy moduł dla data engineering.
# Collections to 80% codziennego Pythona.
# =============================================================================


# =============================================================================
# ŚCIĄGA STRUKTUR DANYCH — KIEDY CZEGO UŻYWAĆ
# =============================================================================
#
# LISTA []            – kolejność ważna, elementy mogą się powtarzać
#   ["a", "b", "c"], append(), [0], for x in lista, lista[1:3]
#
# TUPLE ()            – dane NIEZMIENNE, kolejność ważna
#   (1, 2, 3), coordinates, unpacking: x, y, z = tuple
#   SZYBSZE niż listy. Hashowalne → mogą być kluczami słownika.
#
# SET {}              – unikalne elementy, kolejność NIEISTOTNA
#   {"a", "b"}, add(), union(), intersection(), difference()
#   BŁYSKAWICZNE sprawdzanie przynależności: "a" in set → O(1)
#
# DICT {}             – klucz → wartość, błyskawiczny lookup
#   {"name": "Alice"}, dict["name"], .keys(), .values(), .items()
#   Prawdziwy hashmap. Klucze = unikalne, hashable.
#
# GENERATOR (yield)   – leniwe wartości, nie przechowuje w pamięci
#   yield x, next(), for x in generator
#   Idealne do strumieni danych, nieskończonych sekwencji.
#
# COMPREHENSION       – transformacja w jednej linii
#   [x*2 for x in lista if x > 0]          ← list comprehension
#   {x: x*2 for x in lista}                ← dict comprehension
#   {x for x in lista}                      ← set comprehension
# =============================================================================


# =============================================================================
# EX0 — Command Quest (sys.argv)
# =============================================================================
# CO: Czytaj argumenty z linii komend (sys.argv), wyświetl info.
# KONCEPT: sys.argv to lista stringów. [0] = nazwa programu, [1:] = argumenty.
# PLIK: ex0/ft_command_quest.py
# AUTORYZOWANE: sys, sys.argv, len(), print()
#
# sys.argv PRZYKŁAD:
#   $ python3 program.py hello world 42
#   sys.argv = ["program.py", "hello", "world", "42"]
#   sys.argv[0] = "program.py"    ← nazwa skryptu
#   sys.argv[1] = "hello"         ← pierwszy argument
#   len(sys.argv) = 4             ← liczba elementów (program + 3 argumenty)
#
# WAŻNE: Argumenty to ZAWSZE stringi. "42" to string, nie int!
#         Musisz int("42") jeśli chcesz liczbę.

# --- ROZWIĄZANIE (wstaw do ex0/ft_command_quest.py) ---
import sys


def ft_command_quest() -> None:
    """Display command-line argument information."""
    print("=== Command Quest ===")
    args = sys.argv

    if len(args) == 1:
        print("No arguments provided!")

    print(f"Program name: {args[0]}")
    print(f"Arguments received: {len(args) - 1}")

    for i, arg in enumerate(args[1:], start=1):
        print(f"Argument {i}: {arg}")

    print(f"Total arguments: {len(args)}")


if __name__ == "__main__":
    ft_command_quest()


# =============================================================================
# EX1 — Score Cruncher (LISTY)
# =============================================================================
# CO: Czytaj liczby z argv, wrzuć do listy, policz statystyki.
# KONCEPT: Listy — uporządkowane, mutowalne kolekcje.
# PLIK: ex1/ft_score_analytics.py
# AUTORYZOWANE: sys.argv, len(), sum(), max(), min(), int(), print()
#
# OPERACJE NA LISTACH:
#   scores = []              # pusta lista
#   scores.append(42)        # dodaj na końcu
#   scores[0]                # pierwszy element
#   scores[-1]               # ostatni element
#   scores[1:3]              # slice: elementy 1,2
#   len(scores)              # długość
#   sum(scores)              # suma (tylko dla liczb)
#   max(scores), min(scores) # min/max
#   for x in scores:         # iteracja

# --- ROZWIĄZANIE (wstaw do ex1/ft_score_analytics.py) ---
import sys


def ft_score_analytics() -> None:
    """Analyze player scores from command-line arguments."""
    print("=== Player Score Analytics ===")

    if len(sys.argv) < 2:
        print("No scores provided. "
              "Usage: python3 ft_score_analytics.py <score1> <score2> ...")
        return

    scores = []
    for arg in sys.argv[1:]:
        try:
            scores.append(int(arg))
        except ValueError:
            print(f"Invalid score skipped: {arg}")

    if not scores:
        print("No valid scores to analyze.")
        return

    print(f"Scores processed: {scores}")
    print(f"Total players: {len(scores)}")
    print(f"Total score: {sum(scores)}")
    print(f"Average score: {sum(scores) / len(scores):.1f}")
    print(f"High score: {max(scores)}")
    print(f"Low score: {min(scores)}")
    print(f"Score range: {max(scores) - min(scores)}")


if __name__ == "__main__":
    ft_score_analytics()


# =============================================================================
# EX2 — Position Tracker (TUPLE, unpacking, math)
# =============================================================================
# CO: Twórz 3D koordynaty jako tuple (x, y, z). Parsuj string "x,y,z".
#     Obliczaj odległość Euklidesową w 3D.
# KONCEPT: Tuple = niemutowalne, idealne do współrzędnych.
# PLIK: ex2/ft_coordinate_system.py
# AUTORYZOWANE: sys, sys.argv, math, math.sqrt(), tuple(), int(), float(),
#                print(), split()
#
# TUPLE UNPACKING:
#   point = (3, 4, 0)
#   x, y, z = point        # magic! x=3, y=4, z=0
#
#   # Bez unpackingu (brzydko):
#   x = point[0]
#   y = point[1]
#   z = point[2]
#
# DISTANCE FORMULA 3D:
#   d = sqrt((x2-x1)² + (y2-y1)² + (z2-z1)²)
#   W Pythonie: math.sqrt((x2-x1)**2 + (y2-y1)**2 + (z2-z1)**2)
#
# TUPLE SĄ NIEMUTOWALNE:
#   point = (1, 2, 3)
#   point[0] = 5    # TypeError! Nie można zmienić tuple.
#   # Tuple = "write-once, read-many". Jak stałe w C.

# --- ROZWIĄZANIE (wstaw do ex2/ft_coordinate_system.py) ---
import sys
import math


def ft_coordinate_system() -> None:
    """Demonstrate 3D coordinate system using tuples."""
    print("=== Game Coordinate System ===")

    # Tworzenie tuple
    origin = (0, 0, 0)
    position = (10, 20, 5)
    print(f"Position created: {position}")

    # Odległość z wzoru Euklidesa
    dx = position[0] - origin[0]
    dy = position[1] - origin[1]
    dz = position[2] - origin[2]
    distance = math.sqrt(dx**2 + dy**2 + dz**2)
    print(f"Distance between {origin} and {position}: {distance:.2f}")

    # Parsowanie stringu "x,y,z" → tuple
    coord_str = "3,4,0"
    print(f'\nParsing coordinates: "{coord_str}"')
    try:
        parts = coord_str.split(",")                  # ["3", "4", "0"]
        parsed = (int(parts[0]), int(parts[1]), int(parts[2]))
        print(f"Parsed position: {parsed}")

        # Oblicz odległość od origin
        d = math.sqrt(parsed[0]**2 + parsed[1]**2 + parsed[2]**2)
        print(f"Distance between {origin} and {parsed}: {d:.1f}")
    except (ValueError, IndexError) as e:
        print(f"Error parsing coordinates: {e}")

    # Test niepoprawnych danych
    bad_str = "abc,def,ghi"
    print(f'\nParsing invalid coordinates: "{bad_str}"')
    try:
        parts = bad_str.split(",")
        parsed = (int(parts[0]), int(parts[1]), int(parts[2]))
    except ValueError as e:
        print(f"Error parsing coordinates: {e}")
        print(f"Error details - Type: {type(e).__name__}, Args: {e.args}")

    # TUPLE UNPACKING — najważniejsza magia!
    print("\nUnpacking demonstration:")
    player_pos = (3, 4, 0)
    x, y, z = player_pos              # ROZPAKOWANIE
    print(f"Player at x={x}, y={y}, z={z}")
    print(f"Coordinates: X={x}, Y={y}, Z={z}")


if __name__ == "__main__":
    ft_coordinate_system()


# =============================================================================
# EX3 — Achievement Hunter (SETY, operacje na zbiorach)
# =============================================================================
# CO: Zarządzaj achievementami graczy jako sety.
#     union(), intersection(), difference().
# KONCEPT: Sety — unikalne, nieuporządkowane. Operacje jak w matematice.
# PLIK: ex3/ft_achievement_tracker.py
# AUTORYZOWANE: set(), len(), print(), union(), intersection(), difference()
#
# OPERACJE NA SETACH:
#   a | b       = a.union(b)           # suma (wszystkie elementy)
#   a & b       = a.intersection(b)    # część wspólna
#   a - b       = a.difference(b)      # elementy w A ale nie w B
#   a ^ b       = a.symmetric_difference(b)  # w A lub B ale nie w obu
#
# WAŻNE: set NIE zachowuje kolejności!
#   {"c", "a", "b"} może wyświetlić się jako {"a", "c", "b"}

# --- ROZWIĄZANIE (wstaw do ex3/ft_achievement_tracker.py) ---
def ft_achievement_tracker() -> None:
    """Track and analyze player achievements using sets."""
    print("=== Achievement Tracker System ===")

    # Set — {} bez dwukropka (z dwukropkiem to dict!)
    alice = {"first_kill", "level_10", "treasure_hunter", "speed_demon"}
    bob = {"first_kill", "level_10", "boss_slayer", "collector"}
    charlie = {"level_10", "treasure_hunter", "boss_slayer",
               "speed_demon", "perfectionist"}

    print(f"Player alice achievements: {alice}")
    print(f"Player bob achievements: {bob}")
    print(f"Player charlie achievements: {charlie}")

    print("\n=== Achievement Analytics ===")

    # Union — wszystkie unikalne achievementy (suma zbiorów)
    all_achievements = alice.union(bob).union(charlie)
    # Alternatywnie: alice | bob | charlie
    print(f"All unique achievements: {all_achievements}")
    print(f"Total unique achievements: {len(all_achievements)}")

    # Intersection — wspólne dla wszystkich (część wspólna)
    common = alice.intersection(bob).intersection(charlie)
    # Alternatywnie: alice & bob & charlie
    print(f"Common to all players: {common}")

    # Rare — tylko u jednego gracza
    # Algorytm: achievement który jest w sumie wszystkich ALE tylko u jednego
    all_players = [alice, bob, charlie]
    rare = set()
    for ach in all_achievements:
        count = sum(1 for p in all_players if ach in p)
        if count == 1:
            rare.add(ach)
    print(f"Rare achievements (1 player): {rare}")

    # Difference — co ma Alice czego nie ma Bob
    print(f"Alice vs Bob common: {alice & bob}")
    print(f"Alice unique: {alice - bob}")    # w alice ale nie w bob
    print(f"Bob unique: {bob - alice}")      # w bob ale nie w alice


if __name__ == "__main__":
    ft_achievement_tracker()


# =============================================================================
# EX4 — Inventory Master (SŁOWNIKI)
# =============================================================================
# CO: System inwentarza używający dict. Klucz=item, wartość=quantity.
#     Statystyki, kategorie, rekomendacje restock.
# KONCEPT: Dict = klucz → wartość. Najważniejsza struktura w Pythonie.
# PLIK: ex4/ft_inventory_system.py
# AUTORYZOWANE: dict(), len(), print(), keys(), values(), items(), get(),
#                update()
#
# SŁOWNIKI — OPERACJE:
#   d = {}                    # pusty słownik
#   d = {"a": 1, "b": 2}      # słownik z danymi
#   d["c"] = 3                # dodaj/zmień
#   d["a"]                    # odczyt (KeyError jeśli nie ma!)
#   d.get("a", 0)             # odczyt z defaultem (bezpieczny)
#   d.keys()                  # wszystkie klucze
#   d.values()                # wszystkie wartości
#   d.items()                 # pary (klucz, wartość)
#   "a" in d                  # sprawdzanie przynależności
#   del d["a"]                # usuń
#
# DICT VS LIST (wydajność):
#   lista: szukanie elementu → O(n) [przeszukuje całą]
#   dict:  szukanie klucza   → O(1) [hashmap — błyskawiczne]

# --- ROZWIĄZANIE (wstaw do ex4/ft_inventory_system.py) ---
import sys


def ft_inventory_system() -> None:
    """Game inventory management using dictionaries."""
    print("=== Inventory System Analysis ===")

    # Parsuj argumenty: "sword:1 potion:5 shield:2"
    # Budujemy słownik z argv
    inventory: dict[str, int] = {}

    for arg in sys.argv[1:]:
        try:
            item, qty = arg.split(":")
            inventory[item] = int(qty)
        except (ValueError, AttributeError):
            print(f"Skipping invalid format: {arg}")

    if not inventory:
        print("No inventory data. "
              "Usage: python3 ft_inventory_system.py item:qty ...")
        return

    total_items = sum(inventory.values())
    unique_items = len(inventory)
    print(f"Total items in inventory: {total_items}")
    print(f"Unique item types: {unique_items}")

    # Wyświetlamy posortowane po ilości (najwięcej → najmniej)
    print("\n=== Current Inventory ===")
    sorted_items = sorted(inventory.items(), key=lambda x: x[1], reverse=True)
    for item, qty in sorted_items:
        pct = (qty / total_items) * 100
        print(f"{item}: {qty} units ({pct:.1f}%)")

    # Statystyki
    print("\n=== Inventory Statistics ===")
    most = max(inventory, key=inventory.get)
    least = min(inventory, key=inventory.get)
    print(f"Most abundant: {most} ({inventory[most]} units)")
    print(f"Least abundant: {least} ({inventory[least]} units)")

    # Kategorie
    print("\n=== Item Categories ===")
    categories = {"Abundant": {}, "Moderate": {}, "Scarce": {}}
    for item, qty in inventory.items():
        if qty >= 5:
            categories["Abundant"][item] = qty
        elif qty >= 2:
            categories["Moderate"][item] = qty
        else:
            categories["Scarce"][item] = qty

    for cat, items in categories.items():
        if items:
            print(f"{cat}: {items}")

    # Restock suggestions (qty == 1)
    restock = [item for item, qty in inventory.items() if qty <= 1]
    if restock:
        print(f"\n=== Management Suggestions ===")
        print(f"Restock needed: {restock}")

    # Demo metod słownika
    print("\n=== Dictionary Properties Demo ===")
    print(f"Dictionary keys: {list(inventory.keys())}")
    print(f"Dictionary values: {list(inventory.values())}")
    print(f"Sample lookup - 'sword' in inventory: {'sword' in inventory}")


if __name__ == "__main__":
    ft_inventory_system()


# =============================================================================
# EX5 — Stream Wizard (GENERATORY, yield)
# =============================================================================
# CO: Generatory tworzące dane "na żądanie" zamiast trzymać wszystko w RAM.
#     Gra: 1000 eventów, stream przetwarza je po kolei.
# KONCEPT: Generator = funkcja z yield. Zwraca iterator.
# PLIK: ex5/ft_data_stream.py
# AUTORYZOWANE: next(), iter(), range(), len(), print()
#
# GENERATOR vs LISTA:
#   Lista:   wszystko w RAM, szybki dostęp, ale memory-heavy
#   Generator: jedna wartość naraz, leniwy, memory-light
#
#   def generator():
#       yield 1     # zwróć 1 i ZATRZYMAJ SIĘ
#       yield 2     # przy następnym wywołaniu, zacznij TU
#       yield 3
#
#   for x in generator():  # for automatycznie woła next()
#       print(x)
#
# KIEDY GENERATOR:
#   - Duże pliki (czytanie linia po linii)
#   - Strumienie danych (real-time)
#   - Nieskończone sekwencje (Fibonacci, liczby pierwsze)
#   - Pipeline'y danych (przetwarzanie krok po kroku)

# --- ROZWIĄZANIE (wstaw do ex5/ft_data_stream.py) ---
import random


def generate_game_events(count: int):
    """
    Generator: yields game events one by one.
    Does NOT store all events in memory!
    """
    players = ["alice", "bob", "charlie", "diana", "eve"]
    actions = ["killed monster", "found treasure", "leveled up",
               "died", "used potion", "crafted item"]

    for i in range(1, count + 1):
        player = random.choice(players)
        level = random.randint(1, 20)
        action = random.choice(actions)
        yield f"Event {i}: Player {player} (level {level}) {action}"


def fibonacci(n: int):
    """Generator: Fibonacci sequence up to n numbers."""
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b


def is_prime(n: int) -> bool:
    """Check if a number is prime."""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def primes():
    """Generator: infinite prime numbers."""
    n = 2
    while True:
        if is_prime(n):
            yield n
        n += 1


def ft_data_stream() -> None:
    """Demonstrate generators for memory-efficient data processing."""
    print("=== Game Data Stream Processor ===")

    total_events = 1000
    print(f"Processing {total_events} game events...")

    # Stream processing — nie trzymamy eventów w liście!
    # Generator tworzy je po jednym, zużycie RAM = stałe.
    high_level = 0
    treasure_count = 0
    levelup_count = 0

    for event in generate_game_events(total_events):
        if "level 1" in event:     # level 10-19
            pass  # Just for counting
        if "treasure" in event:
            treasure_count += 1
        if "leveled up" in event:
            levelup_count += 1

    # Pokaż tylko pierwsze 3 eventy (próbka)
    print("Sample events:")
    for i, event in enumerate(generate_game_events(3), 1):
        print(f"  {event}")

    print(f"\n=== Stream Analytics ===")
    print(f"Total events processed: {total_events}")
    print(f"Treasure events: {treasure_count}")
    print(f"Level-up events: {levelup_count}")
    print("Memory usage: Constant (streaming)")

    # Fibonacci demo
    print(f"\n=== Generator Demonstration ===")
    fib = list(fibonacci(10))
    print(f"Fibonacci sequence (first 10): {', '.join(map(str, fib))}")

    # Primes demo
    p = primes()
    first_primes = [next(p) for _ in range(5)]
    print(f"Prime numbers (first 5): {', '.join(map(str, first_primes))}")


if __name__ == "__main__":
    ft_data_stream()


# =============================================================================
# EX6 — Data Alchemist (COMPREHENSIONS — list, dict, set)
# =============================================================================
# CO: Użyj comprehensions do transformacji danych — wszystko w jednym dashbordzie.
# KONCEPT: Comprehension = zwięzły zapis transformacji/filtrowania kolekcji.
# PLIK: ex6/ft_data_alchemist.py
#
# ⚠️ PDF v3.0: Nazwa pliku to ft_data_alchemist.py (NIE ft_analytics_dashboard.py!)
# AUTORYZOWANE: len(), print(), sum(), max(), min(), sorted()
#
# SKŁADNIA:
#   [wyrażenie for element in kolekcja if warunek]           ← list comp
#   {klucz: wartość for element in kolekcja}                  ← dict comp
#   {wyrażenie for element in kolekcja}                       ← set comp
#
# EKWIWALENT PĘTLI:
#   # comprehension:
#   result = [x*2 for x in data if x > 0]
#
#   # to samo pętlą (dłuższe!):
#   result = []
#   for x in data:
#       if x > 0:
#           result.append(x*2)
#
# ZALETY: czytelność, wydajność (implementowane w C), deklaratywność.
# NIE PRZESADZAJ: jeśli comprehension ma >2 warunki → wyciągnij do pętli.

# --- ROZWIĄZANIE (wstaw do ex6/ft_analytics_dashboard.py) ---
def ft_data_alchemist() -> None:
    """Demonstrate list/dict/set comprehensions for game analytics."""
    print("=== Game Analytics Dashboard ===")

    # ----- SAMPLE DATA (hardcoded — tak jak każe specyfikacja) -----
    players = ["alice", "bob", "charlie", "diana", "eve"]
    scores = [2300, 1800, 2150, 2050, 950]
    achievements = [
        {"first_kill", "level_10", "treasure_hunter",
         "speed_demon", "boss_slayer"},
        {"first_kill", "level_10", "collector"},
        {"level_10", "treasure_hunter", "boss_slayer",
         "speed_demon", "perfectionist", "dragon_slayer",
         "crafting_master"},
        {"first_kill", "level_10", "speed_demon", "explorer"},
        {"first_kill"},
    ]

    # ---- LIST COMPREHENSIONS ----
    print("\n=== List Comprehension Examples ===")

    # Filtrowanie: gracze z >2000 punktów
    high_scorers = [p for p, s in zip(players, scores) if s > 2000]
    print(f"High scorers (>2000): {high_scorers}")

    # Transformacja: podwojone wyniki
    doubled = [s * 2 for s in scores]
    print(f"Scores doubled: {doubled}")

    # Aktywni gracze (mający >1 achievement)
    active = [p for p, ach in zip(players, achievements) if len(ach) > 1]
    print(f"Active players: {active}")

    # ---- DICT COMPREHENSIONS ----
    print("\n=== Dict Comprehension Examples ===")

    # Mapowanie: gracz → wynik
    player_scores = {p: s for p, s in zip(players, scores)}
    print(f"Player scores: {player_scores}")

    # Kategorie wyników: high(>2000), medium(1000-2000), low(<1000)
    categories = {"high": 0, "medium": 0, "low": 0}
    for s in scores:
        if s > 2000:
            categories["high"] += 1
        elif s >= 1000:
            categories["medium"] += 1
        else:
            categories["low"] += 1
    print(f"Score categories: {categories}")

    # Gracz → liczba achievementów
    ach_counts = {p: len(a) for p, a in zip(players, achievements)}
    print(f"Achievement counts: {ach_counts}")

    # ---- SET COMPREHENSIONS ----
    print("\n=== Set Comprehension Examples ===")

    # Wszystkie unikalne achievmenty
    all_ach = {ach for player_ach in achievements for ach in player_ach}
    print(f"Unique achievements: {all_ach}")

    # Gracze którzy mają "first_kill"
    first_killers = {p for p, ach in zip(players, achievements)
                     if "first_kill" in ach}
    print(f"Players with first_kill: {first_killers}")

    # ---- COMBINED ANALYSIS ----
    print("\n=== Combined Analysis ===")
    print(f"Total players: {len(players)}")
    print(f"Total unique achievements: {len(all_ach)}")
    print(f"Average score: {sum(scores) / len(scores):.1f}")

    top_idx = scores.index(max(scores))
    top_player = players[top_idx]
    print(f"Top performer: {top_player} "
          f"({scores[top_idx]} points, "
          f"{len(achievements[top_idx])} achievements)")


if __name__ == "__main__":
    ft_data_alchemist()


# =============================================================================
# ŚCIĄGA — KIEDY CZEGO UŻYWAĆ
# =============================================================================
#
# LISTA:     uporządkowane dane, duplikaty OK, potrzebujesz indeksu
# TUPLE:     dane NIEZMIENNE, współrzędne, klucze słownika, zwracanie wielu
#            wartości z funkcji
# SET:       unikalność, szybkie "czy X jest w kolekcji", operacje zbiorów
# DICT:      klucz→wartość, szybki lookup, zagnieżdżone struktury
# GENERATOR: duże dane, strumienie, nieskończone sekwencje, pipeline'y
# COMPREHENSION: transformacja/filtrowanie w jednej linii
#
# =============================================================================
# RESOURCES:
#   - Python collections docs: https://docs.python.org/3/tutorial/datastructures.html
#   - Generators: https://realpython.com/introduction-to-python-generators/
#   - Comprehensions: https://realpython.com/list-comprehension-python/
#   - Big-O cheat sheet: https://www.bigocheatsheet.com/
#   - Visualizing data structures: https://pythontutor.com/
# =============================================================================
