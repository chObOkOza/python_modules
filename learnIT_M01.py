# =============================================================================
# learnIT_M01 — CodeCultivation: OOP (PDF v3.2)
# =============================================================================
# Temat: Klasy, obiekty, dziedziczenie, enkapsulacja, metody specjalne.
#        Budujemy system zarządzania ogrodem — od pojedynczej rośliny do
#        pełnej platformy analitycznej.
#
# Jak używać:
#   1. Czytaj sekcjami (ex0 → ex1 → ... → ex6).
#   2. Każde ćwiczenie buduje na poprzednim — nie skacz.
#   3. Wpisz kod sam, testuj python3 nazwa_pliku.py.
#   4. Tłumacz sobie każdą linię na głos — na ewaluacji to sprawdzają.
#
# WAŻNE: Od M01 MOŻESZ używać if __name__ == "__main__": do testowania.
#         Type hints ZALECANE. Docstringi OBOWIĄZKOWE.
#         PascalCase dla klas, snake_case dla funkcji i zmiennych.
# =============================================================================


# =============================================================================
# EX0 — Garden Intro (struktura programu, __name__ == "__main__")
# =============================================================================
# CO: Pierwszy program. Uruchamiasz przez `python3 ft_garden_intro.py`.
#     Wyświetla informacje o roślinie.
# KONCEPT:
#   - if __name__ == "__main__": — kod w tym bloku wykona się TYLKO gdy
#     plik jest uruchomiony BEZPOŚREDNIO (python3 plik.py).
#     Jeśli zaimportujesz plik (import plik) → ten blok NIE działa.
#   - Shebang #!/usr/bin/env python3 — pierwsza linia, pozwala uruchomić
#     przez ./plik.py (po chmod +x). NIE jest wymagane, ale warto znać.
# PLIK: ex0/ft_garden_intro.py
# AUTORYZOWANE: print()
#
# STRUKTURA:
#   #!/usr/bin/env python3       ← opcjonalny shebang
#   """Docstring modułu"""
#   # zmienne
#   # kod w if __name__ == "__main__":
#
# CIEKAWOSTKA: Jak usuniesz if __name__ == "__main__": to print wykona się
#   też przy imporcie! Dlatego to zabezpieczenie jest ważne.

# --- ROZWIĄZANIE (wstaw do ex0/ft_garden_intro.py) ---
#!/usr/bin/env python3
"""My first Python program - garden introduction."""

if __name__ == "__main__":
    plant_name = "Rose"
    plant_height = 25
    plant_age = 30

    print("=== Welcome to My Garden ===")
    print(f"Plant: {plant_name}")
    print(f"Height: {plant_height}cm")
    print(f"Age: {plant_age} days")
    print("=== End of Program ===")


# =============================================================================
# EX1 — Garden Data Organizer (KLASY, pierwsza klasa!)
# =============================================================================
# CO: Stwórz klasę Plant (blueprint/foremka) i użyj jej do 3+ roślin.
# KONCEPT: Klasa = szablon. Obiekt/instancja = konkretny egzemplarz.
# PLIK: ex1/ft_garden_data.py
# AUTORYZOWANE: print(), range()
#
# ANATOMIA KLASY:
#   class Plant:                      # definicja klasy (PascalCase!)
#       def __init__(self, name, height, age):  # konstruktor
#           self.name = name          # atrybut instancji
#           self.height = height      # self = "ta konkretna instancja"
#           self.age = age
#
# KLUCZOWE: self to referencja do obiektu. Przy wywołaniu: Plant("Rose", 25, 30)
#   Python automatycznie przekazuje self. Nie piszemy go jawnie!
#
# PORÓWNANIE C VS PYTHON:
#   C:       struct Plant { char* name; int height; int age; };
#   Python:  class Plant: ...  (wszystko w jednym, dane + metody)
#
#   C:       void plant_init(Plant* self, char* name, int h, int a)
#   Python:  def __init__(self, name, height, age)  ← self jest jak this*

# --- ROZWIĄZANIE (wstaw do ex1/ft_garden_data.py) ---
class Plant:
    """Blueprint for any plant in the garden."""

    def __init__(self, name: str, height: int, age: int) -> None:
        """Initialize a new plant with name, height, and age."""
        self.name = name
        self.height = height
        self.age = age

    def get_info(self) -> str:
        """Return a formatted string with plant information."""
        return f"{self.name}: {self.height}cm, {self.age} days old"


if __name__ == "__main__":
    print("=== Garden Plant Registry ===")

    # Tworzymy 3 OBIEKTY (instancje) z KLASY Plant (szablonu)
    plants = [
        Plant("Rose", 25, 30),
        Plant("Sunflower", 80, 45),
        Plant("Cactus", 15, 120),
    ]

    for plant in plants:
        print(plant.get_info())


# =============================================================================
# EX2 — Plant Growth Simulator (METODY modyfikujące stan)
# =============================================================================
# CO: Dodaj do Plant metody grow() i age() które ZMIENIAJĄ stan obiektu.
#     Zasymuluj tydzień wzrostu.
# KONCEPT: Metody instancyjne modyfikują atrybuty przez self.
# PLIK: ex2/ft_plant_growth.py
# AUTORYZOWANE: print(), range()
#
# WAŻNE: grow(cm) dodaje cm do height. age() dodaje 1 dzień.
#         get_info() zwraca aktualny stan — wywołujesz po zmianach.

# --- ROZWIĄZANIE (wstaw do ex2/ft_plant_growth.py) ---
class Plant:
    """A plant that can grow and age."""

    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def grow(self, cm: int) -> None:
        """Increase plant height by given centimeters."""
        self.height += cm

    def age_one_day(self) -> None:
        """Increase plant age by one day."""
        self.age += 1

    def get_info(self) -> str:
        """Return current plant status."""
        return f"{self.name}: {self.height}cm, {self.age} days old"


if __name__ == "__main__":
    rose = Plant("Rose", 25, 30)
    print("=== Day 1 ===")
    print(rose.get_info())

    # Symulacja tygodnia (7 dni)
    for day in range(2, 8):
        rose.grow(1)          # +1cm każdego dnia
        rose.age_one_day()    # +1 dzień

    print("=== Day 7 ===")
    print(rose.get_info())
    print(f"Growth this week: +{7 * 1}cm")


# =============================================================================
# EX3 — Plant Factory (KONSTRUKTOR z parametrami)
# =============================================================================
# CO: Użyj __init__ do tworzenia roślin z różnymi wartościami startowymi.
#     5+ roślin, różne parametry.
# KONCEPT: Konstruktor (__init__) to metoda, która odpala się automatycznie
#          przy tworzeniu obiektu. Ustawia stan początkowy.
# PLIK: ex3/ft_plant_factory.py
# AUTORYZOWANE: print(), range()
#
# Dunder methods = "double underscore" = magiczne metody Pythona:
#   __init__   → konstruktor (wywołany przez Plant(...))
#   __str__    → tekstowa reprezentacja (wywołana przez str(obj), print(obj))
#   __repr__   → reprezentacja dla developera (wywołana w debugerze, listach)

# --- ROZWIĄZANIE (wstaw do ex3/ft_plant_factory.py) ---
class Plant:
    """A plant with a constructor for easy creation."""

    def __init__(self, name: str, height: int, age: int) -> None:
        """Initialize plant with starting values."""
        self.name = name
        self.height = height
        self.age = age

    def get_info(self) -> str:
        """Return formatted plant description."""
        return f"{self.name} ({self.height}cm, {self.age} days)"


if __name__ == "__main__":
    print("=== Plant Factory Output ===")

    # Konstruktor z parametrami = każda roślina ma inne wartości od startu
    plants = [
        Plant("Rose", 25, 30),
        Plant("Oak", 200, 365),
        Plant("Cactus", 5, 90),
        Plant("Sunflower", 80, 45),
        Plant("Fern", 15, 120),
    ]

    for p in plants:
        print(f"Created: {p.get_info()}")

    print(f"Total plants created: {len(plants)}")


# =============================================================================
# EX4 — Garden Security System (ENKAPSULACJA)
# =============================================================================
# CO: Chroń dane rośliny przed bezpośrednim dostępem. Użyj getterów/setterów.
# KONCEPT: Enkapsulacja = ukrywanie danych wewnątrz obiektu.
# PLIK: ex4/ft_garden_security.py
# AUTORYZOWANE: print(), range()
#
# ENKAPSULACJA W PYTHONIE:
#   self.__height = height    # __ = "name mangling" → _ClassName__height
#                              # Konwencja: NIE dotykaj tego z zewnątrz!
#   def get_height(self):     # GETTER — bezpieczny odczyt
#       return self.__height
#   def set_height(self, h):  # SETTER — walidacja przed zapisem
#       if h < 0:
#           print("Error!")
#       else:
#           self.__height = h
#
# PYTHON vs C++/Java:
#   Python nie ma "private" naprawdę — to konwencja.
#   _single_underscore = "protected" (umowa, nie dotykaj)
#   __double_underscore = name mangling (Python zmienia nazwę, ale da się obejść)
#   W praktyce: używaj _ i __ jako sygnału dla innych programistów.

# --- ROZWIĄZANIE (wstaw do ex4/ft_garden_security.py) ---
class SecurePlant:
    """A plant with protected data — encapsulation demo."""

    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.__height = 0     # start od 0, potem przez setter
        self.__age = 0
        # Używamy setterów żeby przeszły walidację
        self.set_height(height)
        self.set_age(age)

    def get_height(self) -> int:
        """Safe access to height."""
        return self.__height

    def get_age(self) -> int:
        """Safe access to age."""
        return self.__age

    def set_height(self, cm: int) -> None:
        """Set height with validation — no negative values."""
        if cm < 0:
            print(f"Invalid operation attempted: height {cm}cm [REJECTED]")
            print("Security: Negative height rejected")
        else:
            self.__height = cm
            print(f"Height updated: {cm}cm [OK]")

    def set_age(self, days: int) -> None:
        """Set age with validation — no negative values."""
        if days < 0:
            print(f"Invalid operation attempted: age {days} days [REJECTED]")
            print("Security: Negative age rejected")
        else:
            self.__age = days
            print(f"Age updated: {days} days [OK]")

    def get_info(self) -> str:
        """Return current secure plant status."""
        return f"{self.name} ({self.get_height()}cm, {self.get_age()} days)"


if __name__ == "__main__":
    print("=== Garden Security System ===")

    rose = SecurePlant("Rose", 25, 30)
    print(f"Plant created: {rose.name}")

    # Próba złamania — zostanie odrzucona
    rose.set_height(-5)

    print(f"Current plant: {rose.get_info()}")


# =============================================================================
# EX5 — Specialized Plant Types (DZIEDZICZENIE)
# =============================================================================
# CO: Plant → Flower, Tree, Vegetable. Każdy typ ma unikalne cechy.
# KONCEPT: Dziedziczenie — dziecko ma wszystko co rodzic + własne rzeczy.
# PLIK: ex5/ft_plant_types.py
# AUTORYZOWANE: super(), print(), range()
#
# DZIEDZICZENIE:
#   class Flower(Plant):          # Flower dziedziczy po Plant
#       def __init__(self, ...):  # własny konstruktor
#           super().__init__(...) # WYWOŁAJ KONSTRUKTOR RODZICA!
#
# super() = "mój rodzic". super().__init__() = "rodzicu, zrób swoją robotę".
# Bez super() — atrybuty rodzica (name, height, age) NIE zostaną ustawione.
#
# isinstance() = sprawdza czy obiekt jest danej klasy (lub dziedziczy):
#   isinstance(rose, Plant)   → True (Flower dziedziczy po Plant)
#   isinstance(rose, Flower)  → True
#   isinstance(oak, Flower)   → False

# --- ROZWIĄZANIE (wstaw do ex5/ft_plant_types.py) ---
class Plant:
    """Base class for all plants."""

    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age

    def get_info(self) -> str:
        """Return basic plant info."""
        return f"{self.name}: {self.height}cm, {self.age} days"


class Flower(Plant):
    """A flowering plant with color and blooming ability."""

    def __init__(self, name: str, height: int, age: int, color: str) -> None:
        super().__init__(name, height, age)   # ← KLUCZOWE: woła __init__ rodzica
        self.color = color

    def bloom(self) -> None:
        """Make the flower bloom!"""
        print(f"{self.name} is blooming beautifully!")

    def get_info(self) -> str:
        """Override: add color to parent's info."""
        return f"{super().get_info()}, {self.color} color"


class Tree(Plant):
    """A tree with trunk diameter."""

    def __init__(self, name: str, height: int, age: int,
                 trunk_diameter: int) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        """Calculate approximate shade area."""
        shade = 3.14 * (self.trunk_diameter / 2) ** 2
        print(f"{self.name} provides {shade:.0f} square meters of shade")

    def get_info(self) -> str:
        return f"{super().get_info()}, {self.trunk_diameter}cm diameter"


class Vegetable(Plant):
    """A vegetable with harvest season and nutrition."""

    def __init__(self, name: str, height: int, age: int,
                 harvest_season: str, nutritional_value: str) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def get_info(self) -> str:
        return (f"{super().get_info()}, {self.harvest_season} harvest, "
                f"rich in {self.nutritional_value}")


if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    rose = Flower("Rose", 25, 30, "red")
    oak = Tree("Oak", 500, 1825, 50)
    tomato = Vegetable("Tomato", 80, 90, "summer", "vitamin C")

    print(rose.get_info())
    rose.bloom()

    print(oak.get_info())
    oak.produce_shade()

    print(tomato.get_info())


# =============================================================================
# EX6 — Garden Analytics (WSZYSTKO RAZEM + static/classmethod)
# ⚠️ PDF v3.2: Nazwa to "Garden Analytics" (nie "Garden Analytics Platform")
# =============================================================================
# CO: Pełny system: Plant → FloweringPlant → PrizeFlower,
#     Garden (kolekcja roślin), GardenManager (zarządza ogrodami),
#     GardenStats (wewnętrzna klasa do statystyk).
# KONCEPT: @classmethod, @staticmethod, nested classes.
# PLIK: ex6/ft_garden_analytics.py  (nazwa pliku bez zmian)
# AUTORYZOWANE: super(), print(), range(), staticmethod(), classmethod()
#
# TRZY TYPY METOD:
#   def method(self, x):       # INSTANCE METHOD — działa na konkretnym obiekcie
#                              # self = obiekt, ma dostęp do atrybutów
#
#   @classmethod               # CLASS METHOD — działa na KLASIE, nie obiekcie
#   def method(cls, x):        # cls = klasa (np. GardenManager)
#                              # nie ma dostępu do self.xxx, tylko do cls.xxx
#                              # użycie: GardenManager.create_network()
#
#   @staticmethod              # STATIC METHOD — zwykła funkcja w namespace klasy
#   def method(x):             # nie ma self ani cls
#                              # użycie: GardenManager.validate_height(50)
#                              # odpowiednik: funkcja pomocnicza w namespace
#
# KIEDY CO:
#   instance  → gdy potrzebujesz danych obiektu (self.name, self.height)
#   class     → factory methods, alternative constructors
#   static    → utility functions powiązane z klasą, ale bez dostępu do danych

# --- ROZWIĄZANIE (wstaw do ex6/ft_garden_analytics.py) ---
class Plant:
    """Base plant class."""

    def __init__(self, name: str, height: int, age: int) -> None:
        self.name = name
        self.__height = height
        self.__age = age

    def get_height(self) -> int:
        return self.__height

    def get_age(self) -> int:
        return self.__age

    def get_info(self) -> str:
        return f"{self.name}: {self.get_height()}cm"

    def grow(self, cm: int) -> None:
        self.__height += cm


class FloweringPlant(Plant):
    """A plant that flowers."""

    def __init__(self, name: str, height: int, age: int,
                 color: str, blooming: bool) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.blooming = blooming

    def get_info(self) -> str:
        base = super().get_info()
        state = "blooming" if self.blooming else "not blooming"
        return f"{base}, {self.color} flowers ({state})"


class PrizeFlower(FloweringPlant):
    """An award-winning flowering plant."""

    def __init__(self, name: str, height: int, age: int,
                 color: str, blooming: bool, prize_points: int) -> None:
        super().__init__(name, height, age, color, blooming)
        self.prize_points = prize_points

    def get_info(self) -> str:
        base = super().get_info()
        return f"{base}, Prize points: {self.prize_points}"


class Garden:
    """A garden containing multiple plants."""

    def __init__(self, name: str) -> None:
        self.name = name
        self.plants: list = []
        self.total_growth: int = 0

    def add_plant(self, plant: Plant) -> None:
        """Add a plant to this garden."""
        self.plants.append(plant)
        print(f"Added {plant.name} to {self.name}'s garden")

    def display(self) -> None:
        """Print garden report."""
        print(f"\n=== {self.name}'s Garden Report ===")
        print("Plants in garden:")
        for plant in self.plants:
            print(f"- {plant.get_info()}")


class GardenManager:
    """Manages multiple gardens with analytics."""

    def __init__(self) -> None:
        self.gardens: list = []

    def add_garden(self, garden: Garden) -> None:
        self.gardens.append(garden)

    @classmethod
    def create_garden_network(cls):
        """Class method: factory that creates a pre-configured manager."""
        manager = cls()
        manager.add_garden(Garden("Alice"))
        manager.add_garden(Garden("Bob"))
        return manager

    @staticmethod
    def validate_height(h: int) -> bool:
        """Static method: utility for height validation."""
        return 0 <= h <= 10000

    class GardenStats:
        """Nested class: analytics for a single garden."""

        @staticmethod
        def count_plants(garden: Garden) -> int:
            return len(garden.plants)

        @staticmethod
        def get_total_growth(garden: Garden) -> int:
            return garden.total_growth

        def count_types(self, garden: Garden) -> str:
            """Count regular, flowering, and prize plants."""
            regular = 0
            flowering = 0
            prize = 0
            for plant in garden.plants:
                if isinstance(plant, PrizeFlower):
                    prize += 1
                elif isinstance(plant, FloweringPlant):
                    flowering += 1
                else:
                    regular += 1
            return (f"{regular} regular, {flowering} flowering, "
                    f"{prize} prize flowers")

        def garden_score(self, garden: Garden) -> int:
            """Calculate total garden score."""
            total = 0
            for plant in garden.plants:
                total += plant.get_height()
                if isinstance(plant, PrizeFlower):
                    total += plant.prize_points
            return total


if __name__ == "__main__":
    print("=== Garden Management System Demo ===\n")

    # 1. Tworzymy sieć ogrodów (classmethod)
    manager = GardenManager.create_garden_network()
    alice = manager.gardens[0]
    bob = manager.gardens[1]

    # 2. Dodajemy rośliny
    alice.add_plant(Plant("Oak Tree", 100, 0))
    alice.add_plant(FloweringPlant("Rose", 25, 30, "red", True))
    alice.add_plant(PrizeFlower("Sunflower", 51, 25, "yellow", True, 10))

    # 3. Wzrost
    print("\nAlice is helping all plants grow...")
    for garden in manager.gardens:
        for plant in garden.plants:
            plant.grow(1)
            garden.total_growth += 1
            print(f"{plant.name} grew 1cm")

    # 4. Raport
    alice.display()

    # 5. Statystyki (nested class + static methods)
    stats = GardenManager.GardenStats()
    print(f"\nPlants added: {stats.count_plants(alice)}, "
          f"Total growth: {stats.get_total_growth(alice)}cm")
    print(f"Plant types: {stats.count_types(alice)}")

    # 6. Height validation (staticmethod)
    print(f"Height validation test: {GardenManager.validate_height(50)}")

    # 7. Scores
    print(f"Garden scores - Alice: {stats.garden_score(alice)}, "
          f"Bob: {stats.garden_score(bob)}")
    print(f"Total gardens managed: {len(manager.gardens)}")


# =============================================================================
# ŚCIĄGA OOP — NAJWAŻNIEJSZE TERMINY
# =============================================================================
#
# KLASA vs OBIEKT:
#   class Plant:           # szablon/foremka (definiuje co ma każda roślina)
#       def __init__(...)
#   rose = Plant("Rose")   # obiekt/instancja (konkretna roślina)
#
# self:
#   self.name = name       # atrybut INSTANCJI — każdy obiekt ma własną kopię
#   rose.name → "Rose"     # dostęp przez kropkę
#
# __init__:
#   Konstruktor — wywoływany automatycznie gdy robisz Plant(...).
#   Ustawia stan początkowy obiektu.
#
# DZIEDZICZENIE:
#   class Flower(Plant):   # Flower JEST Plant + ma dodatkowe rzeczy
#   super().__init__(...)   # wywołaj konstruktor rodzica
#
# ENKAPSULACJA:
#   self.__x = 5           # "prywatny" atrybut (konwencja, nie hardware)
#   def get_x(self): ...   # kontrolowany odczyt
#   def set_x(self, v): ...# kontrolowany zapis z walidacją
#
# @classmethod:
#   Metoda która działa na KLASIE (cls), nie na obiekcie (self).
#   Alternatywny konstruktor: GardenManager.create_network()
#
# @staticmethod:
#   Zwykła funkcja w namespace klasy. Nie ma self ani cls.
#   Narzędzie: Math.sqrt(), GardenManager.validate_height()
#
# NESTED CLASS:
#   class Outer:
#       class Inner: ...
#   Używane do grupowania powiązanych klas (GardenManager.GardenStats).
#
# =============================================================================
# RESOURCES:
#   - Python OOP: https://realpython.com/python3-object-oriented-programming/
#   - super() guide: https://realpython.com/python-super/
#   - @classmethod vs @staticmethod: https://realpython.com/instance-class-and-static-methods-demystified/
#   - Python __dunder__ methods: https://docs.python.org/3/reference/datamodel.html
#   - Video (Corey Schafer OOP): https://www.youtube.com/watch?v=ZDa-Z5JzLYM
# =============================================================================
