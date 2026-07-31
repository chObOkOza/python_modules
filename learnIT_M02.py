# =============================================================================
# learnIT_M02 — Garden Guardian: Exception Handling (PDF v3.0)
# =============================================================================
# ⚠️ UWAGA: To jest wersja z PDF-a (v3.0). Różni się od starego .txt (v2.0)!
#   RÓŻNICE vs stary .txt:
#     - ex0: check_temperature → input_temperature (funkcja zmieniła nazwę!)
#     - ex1: NOWE! ft_raise_exception (raise zamiast return None)
#     - ex2 (stare ex1): TypeError zamiast KeyError
#     - ex3 (stare ex2): bez zmian
#     - ex4 (stare ex3): bez zmian
#     - BRAK ex5 Garden Management System (usunięte w v3.0!)
#     - BRAK starego ex4 Raise Errors (włączone do nowego ex1)
#   UŻYWAJ TEGO PLIKU — jest zgodny z aktualnym PDF-em!
#
# Temat: try/except, finally, raise, własne klasy błędów.
#        Budujemy odporny na błędy system monitorowania ogrodu.
# =============================================================================


# =============================================================================
# FUNDAMENTY EXCEPTION HANDLING
# =============================================================================
#
# SYNTAX:
#   try:
#       # kod który MOŻE rzucić błąd
#       wynik = int("abc")     # ValueError!
#   except ValueError as e:
#       # wykona się TYLKO gdy wystąpi ValueError
#       print(f"Błąd: {e}")
#   except (TypeError, ZeroDivisionError):
#       # łapie kilka typów naraz
#       print("Któryś z tych błędów")
#   finally:
#       # ZAWSZE się wykonuje — nawet po return, nawet po błędzie
#       print("Sprzątam zasoby")
#
# HIERARCHIA BŁĘDÓW:
#   BaseException
#   └── Exception              ← po tym dziedzicz prawie wszystkie błędy
#       ├── ValueError         ← zła wartość (int("abc"))
#       ├── TypeError          ← zły typ ("abc" + 5)
#       ├── ZeroDivisionError  ← dzielenie przez zero
#       ├── FileNotFoundError  ← plik nie istnieje
#       ├── KeyError           ← klucz nie istnieje w słowniku
#       └── IndexError         ← indeks poza zakresem listy
#
# ZASADY:
#   1. Łap KONKRETNE błędy (except ValueError), nie gołe except:
#   2. finally = do sprzątania (zamykanie plików, połączeń)
#   3. raise = rzucasz błąd sam, gdy dane są niepoprawne
#   4. Własne błędy = dziedziczysz po Exception
# =============================================================================


# =============================================================================
# EX0 — First Exception (try/except, ValueError)
# =============================================================================
# CO: Funkcja input_temperature() która konwertuje string → int.
#     TYLKO konwersja — NIE sprawdza zakresów (to będzie w ex1!).
#     Funkcja testowa pokazuje 2 przypadki: dobry i zły.
# KONCEPT: try/except łapie błąd i zamiast crasha daje komunikat.
# PLIK: ex0/ft_first_exception.py
# AUTORYZOWANE: int(), print()
#
# ⚠️ WAŻNE (PDF v3.0): Funkcja nazywa się input_temperature NIE check_temperature!
#         W ex0 TYLKO konwertuje string → int. Zakresy 0-40 są w ex1.
#         test_temperature() NIE test_temperature_input()!

# --- ROZWIĄZANIE (wstaw do ex0/ft_first_exception.py) ---
def input_temperature(temp_str: str) -> int:
    """Convert string to int. Raises ValueError if invalid."""
    return int(temp_str)  # ValueError poleci sam jeśli temp_str nie jest liczbą


def test_temperature() -> None:
    """Demonstrate temperature conversion with valid and invalid input."""
    print("=== Garden Temperature Checker ===")

    tests = ["25", "abc"]
    for t in tests:
        print(f"Input data is '{t}'")
        try:
            temp = input_temperature(t)
            print(f"Temperature is now {temp}°C")
        except ValueError as e:
            print(f"Caught input_temperature error: {e}")

    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()


# =============================================================================
# EX1 — Raise Exception (raise, zakresy temperatur)  ★ NOWE w PDF v3.0! ★
# =============================================================================
# CO: Rozbuduj input_temperature() z ex0. Dodaj sprawdzanie zakresu 0-40.
#     Zamiast return None → RAISE Exception z komunikatem.
# KONCEPT: raise = rzucasz błąd gdy dane są poza zakresem.
# PLIK: ex1/ft_raise_exception.py
# AUTORYZOWANE: int(), print()
#
# ⚠️ KLUCZOWA ZMIANA vs stara wersja:
#    W starej funkcja zwracała None. W nowej RAISE exception.
#    raise jest lepsze niż return None — błąd niesie informację!

# --- ROZWIĄZANIE (wstaw do ex1/ft_raise_exception.py) ---
def input_temperature(temp_str: str) -> int:
    """Convert and validate temperature. Raises ValueError on bad input."""
    temp = int(temp_str)  # ValueError jeśli nie liczba

    if temp < 0:
        raise ValueError(f"{temp}°C is too cold for plants (min 0°C)")
    if temp > 40:
        raise ValueError(f"{temp}°C is too hot for plants (max 40°C)")

    return temp


def test_temperature() -> None:
    """Test with good, bad, and extreme values."""
    print("=== Garden Temperature Checker ===")

    tests = ["25", "abc", "100", "-50"]
    for t in tests:
        print(f"Input data is '{t}'")
        try:
            temp = input_temperature(t)
            print(f"Temperature is now {temp}°C")
        except ValueError as e:
            print(f"Caught input_temperature error: {e}")

    print("\nAll tests completed - program didn't crash!")


if __name__ == "__main__":
    test_temperature()


# =============================================================================
# EX2 — Different Types of Problems (różne błędy, TypeError zamiast KeyError!)
# =============================================================================
# CO: Funkcja garden_operations(n) która rzuca błędy zależnie od n:
#     0=ValueError, 1=ZeroDivisionError, 2=FileNotFoundError, 3=TypeError.
#     Inne n → nic nie robi (return).
# KONCEPT: Python ma różne typy błędów. Możesz łapać je osobno.
# PLIK: ex2/ft_different_errors.py
# AUTORYZOWANE: print(), open(), int()
#
# ⚠️ RÓŻNICA vs stara wersja: TypeError (mieszanie typów) zamiast KeyError!
#    TypeError: "abc" + 5 → can't mix str and int

# --- ROZWIĄZANIE (wstaw do ex2/ft_different_errors.py) ---
def garden_operations(operation_number: int) -> None:
    """Trigger different error types based on operation number."""
    if operation_number == 0:
        int("abc")                      # ValueError
    elif operation_number == 1:
        _ = 1 / 0                       # ZeroDivisionError
    elif operation_number == 2:
        open("missing.txt")             # FileNotFoundError
    elif operation_number == 3:
        _ = "abc" + 5                   # TypeError (mieszanie typów!)
    # Inne wartości → nic nie robią, po prostu return


def test_error_types() -> None:
    """Demonstrate catching different error types."""
    print("=== Garden Error Types Demo ===\n")

    print("Testing ValueError...")
    try:
        garden_operations(0)
    except ValueError as e:
        print(f"Caught ValueError: {e}\n")

    print("Testing ZeroDivisionError...")
    try:
        garden_operations(1)
    except ZeroDivisionError as e:
        print(f"Caught ZeroDivisionError: {e}\n")

    print("Testing FileNotFoundError...")
    try:
        garden_operations(2)
    except FileNotFoundError as e:
        print(f"Caught FileNotFoundError: No such file '{e.filename}'\n")

    print("Testing TypeError...")
    try:
        garden_operations(3)
    except TypeError as e:
        print(f"Caught TypeError: {e}\n")

    # Łapanie KILKU typów JEDNYM except (gdy reakcja jest taka sama)
    print("Testing multiple errors together...")
    for op in [0, 1]:
        try:
            garden_operations(op)
        except (ValueError, ZeroDivisionError):
            print("Caught an error, but program continues!")

    print("\nAll error types tested successfully!")


if __name__ == "__main__":
    test_error_types()


# =============================================================================
# EX3 — Custom Errors (własne klasy błędów)
# =============================================================================
# CO: Stwórz GardenError, PlantError(GardenError), WaterError(GardenError).
#     Użyj ich w funkcjach check_plant(), check_water().
# KONCEPT: Własne błędy = klasy dziedziczące po Exception.
# PLIK: ex3/ft_custom_errors.py
# AUTORYZOWANE: print()
#
# DLACZEGO WŁASNE BŁĘDY?
#   - Semantyka: PlantError znaczy więcej niż gołe Exception
#   - Możesz złapać GardenError i masz wszystkie błędy ogrodowe
#
# HIERARCHIA:
#   GardenError(Exception)     ← bazowy błąd ogrodowy
#   ├── PlantError(GardenError) ← błędy roślin
#   └── WaterError(GardenError) ← błędy wody
#
#   except GardenError → łapie PlantError I WaterError (bo oba dziedziczą!)

# --- ROZWIĄZANIE (wstaw do ex3/ft_custom_errors.py) ---
class GardenError(Exception):
    """Base exception for all garden-related errors."""


class PlantError(GardenError):
    """Raised when something is wrong with a plant."""


class WaterError(GardenError):
    """Raised when something is wrong with watering."""


def check_plant(name: str) -> None:
    """Check plant health, raise PlantError if wilting."""
    if name == "tomato":
        raise PlantError("The tomato plant is wilting!")
    print(f"Plant {name} is healthy!")


def check_water(level: int) -> None:
    """Check water level, raise WaterError if too low."""
    if level < 3:
        raise WaterError("Not enough water in the tank!")
    print(f"Water level {level} is sufficient!")


def test_custom_errors() -> None:
    """Demonstrate custom exception types."""
    print("=== Custom Garden Errors Demo ===\n")

    print("Testing PlantError...")
    try:
        check_plant("tomato")
    except PlantError as e:
        print(f"Caught PlantError: {e}\n")

    print("Testing WaterError...")
    try:
        check_water(1)
    except WaterError as e:
        print(f"Caught WaterError: {e}\n")

    # GardenError łapie WSZYSTKIE błędy ogrodowe (PlantError + WaterError)
    print("Testing catching all garden errors...")
    for func in [lambda: check_plant("tomato"), lambda: check_water(1)]:
        try:
            func()
        except GardenError as e:
            print(f"Caught a garden error: {e}")

    print("\nAll custom error types work correctly!")


if __name__ == "__main__":
    test_custom_errors()


# =============================================================================
# EX4 — Finally Block (sprzątanie zawsze)
# =============================================================================
# CO: Funkcja water_plants() która otwiera system, podlewa, ZAWSZE zamyka.
#     Nawet jeśli roślina jest None → błąd → finally i tak się wykona.
# KONCEPT: finally = kod który wykona się ZAWSZE. Idealny do cleanupu.
# PLIK: ex4/ft_finally_block.py
# AUTORYZOWANE: print()
#
# GDZIE SIĘ UŻYWA:
#   - Zamykanie plików (chociaż with jest lepszy — patrz M04)
#   - Zwalnianie połączeń do bazy danych
#   - Zwalnianie locków
#   - Zamykanie zasobów sieciowych

# --- ROZWIĄZANIE (wstaw do ex4/ft_finally_block.py) ---
def water_plants(plant_list: list) -> None:
    """Water plants with guaranteed cleanup via finally."""
    print("Opening watering system")
    try:
        for plant in plant_list:
            if plant is None:
                raise ValueError("Cannot water None - invalid plant!")
            print(f"Watering {plant}")
    except ValueError as e:
        print(f"Error: {e}")
    finally:
        # To się wykona ZAWSZE — nawet jeśli był błąd
        print("Closing watering system (cleanup)")


def test_watering_system() -> None:
    """Demonstrate finally block behavior."""
    print("=== Garden Watering System ===")

    print("\nTesting normal watering...")
    water_plants(["tomato", "lettuce", "carrots"])
    print("Watering completed successfully!")

    print("\nTesting with error...")
    water_plants(["tomato", None])       # None → błąd → finally i tak działa!

    print("\nCleanup always happens, even with errors!")


if __name__ == "__main__":
    test_watering_system()


# =============================================================================
# ⚠️ PDF v3.0 ma TYLKO 4 ćwiczenia (ex0-ex4).
#    Stare ex4 (Raise Errors) → włączone do nowego ex1.
#    Stare ex5 (Garden Manager) → USUNIĘTE w nowej wersji.
# =============================================================================


# =============================================================================
# ŚCIĄGA EXCEPTION HANDLING
# =============================================================================
#
# STRUKTURA:
#   try:
#       niebezpieczny_kod()
#   except KonkretnyBłąd as e:
#       print(f"Błąd: {e}")
#   finally:
#       cleanup()  # ZAWSZE
#
# WŁASNE BŁĘDY:
#   class MójBłąd(Exception):
#       pass
#   raise MójBłąd("coś poszło nie tak")
#
# DZIEDZICZENIE BŁĘDÓW:
#   class A(Exception): pass
#   class B(A): pass            # except A → łapie też B
#
# NAJWAŻNIEJSZE REGUŁY:
#   1. ZAWSZE łap konkretne błędy (except ValueError, nie except:)
#   2. finally do sprzątania (zawsze się wykonuje)
#   3. raise + dobry komunikat = lepszy debugging
#   4. Program NIE crashuje → recovery
#
# BŁĘDY W PYTHONIE:
#   ValueError        – int("abc"), float("xyz")
#   TypeError         – "abc" + 5 (mieszanie typów!)
#   ZeroDivisionError – 1 / 0
#   FileNotFoundError – open("brak.txt")
#   KeyError          – dict["brak"]
#   IndexError        – lista[100] gdy ma 3 elementy
#
# =============================================================================
# RESOURCES:
#   - Official exceptions: https://docs.python.org/3/library/exceptions.html
#   - Real Python exceptions: https://realpython.com/python-exceptions/
#   - Python tutorial errors: https://docs.python.org/3/tutorial/errors.html
# =============================================================================
