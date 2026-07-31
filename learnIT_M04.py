# =============================================================================
# learnIT_M04 — Cyber Archives: File I/O (PDF v3.0)
# =============================================================================
# ⚠️ UWAGA: To jest wersja z PDF-a (v3.0). Różni się od starego .txt (v2.0)!
#   RÓŻNICE vs stary .txt:
#     - TYLKO 4 ćwiczenia (ex0-ex3), BRAK ex4 Crisis Response!
#     - ex0 używa sys.argv do nazwy pliku (nie hardcoded)
#     - ex1 ROZBUDOWUJE kod z ex0 (dodaje #, pyta o nazwę pliku)
#     - NIE WOLNO używać `with` przed ex3!
#     - Wymaga type hints + mypy
#   UŻYWAJ TEGO PLIKU — jest zgodny z aktualnym PDF-em!
#
# Temat: Czytanie i pisanie plików, sys.argv, with statement,
#        stdin/stdout/stderr.
# =============================================================================


# =============================================================================
# FUNDAMENTY PLIKÓW W PYTHONIE
# =============================================================================
#
# TRYBY OTWIERANIA:
#   open("plik", "r")   – read (czytanie) — DOMYŚLNY. Plik musi istnieć.
#   open("plik", "w")   – write (zapis) — NADPISUJE plik. Tworzy jeśli nie ma.
#   open("plik", "a")   – append (dopisuje) — dopisuje na końcu.
#
# ZŁOTA ZASADA: ZAWSZE zamykaj plik!
#   f = open("plik", "r")    # otwarcie
#   content = f.read()       # czytanie
#   f.close()                # ZAMYKANIE — kluczowe!
#
#   # Od ex3: lepszy sposób — `with` (context manager):
#   with open("plik", "r") as f:   # automatycznie zamknie plik
#       content = f.read()
#
# ⚠️ WAŻNE: W M04 NIE WOLNO używać `with` przed ex3!
#    ex0 i ex1 = ręczne open()/close()
#    ex2 = stdin/stdout/stderr
#    ex3 = `with` statement
#
# METODY PLIKU:
#   f.read()           – cały plik jako string
#   f.readline()       – jedna linia (z \n na końcu)
#   f.readlines()      – wszystkie linie jako lista
#   f.write(text)      – zapisz string
#   for line in f:     – iteracja po liniach
#
# TRZY STRUMIENIE (sys):
#   sys.stdin   – standard input (klawiatura, pipe)
#   sys.stdout  – standard output (terminal)
#   sys.stderr  – standard error (błędy, logi — osobny kanał)
# =============================================================================


# =============================================================================
# EX0 — Ancient Text Recovery (czytanie pliku, sys.argv)
# =============================================================================
# CO: Weź nazwę pliku z sys.argv[1], otwórz go, wypisz linie jako [FRAGMENT].
#     Obsłuż brak pliku (FileNotFoundError) i brak argumentu.
# KONCEPT: sys.argv do przekazywania nazwy pliku. Ręczne open/close.
# PLIK: ex0/ft_ancient_text.py
# AUTORYZOWANE: import sys, sys.argv, len(), open(), import typing, typing.IO,
#                io.read(), io.close(), print()
#
# ⚠️ WAŻNE: Plik jest przekazywany przez command line, NIE hardcoded!
#    $ python3 ft_ancient_text.py ancient_fragment.txt   ← DOBRZE
#    Nie: open("ancient_fragment.txt") na sztywno        ← ŹLE
#
# ⚠️ NIE używaj `with`! Ręczne open() i close().

# --- ROZWIĄZANIE (wstaw do ex0/ft_ancient_text.py) ---
import sys
from typing import IO


def ft_ancient_text() -> None:
    """Recover ancient text from a file specified via command line."""
    # Sprawdź czy podano nazwę pliku
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return

    filename = sys.argv[1]

    try:
        f: IO = open(filename, "r")
    except FileNotFoundError:
        print(f"Error opening file '{filename}': "
              f"[Errno 2] No such file or directory: '{filename}'")
        return

    print(f"=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")

    content = f.read()
    f.close()                        # RĘCZNE zamknięcie!

    print(f"File '{filename}' closed.")

    # Wyświetl linie jako FRAGMENTY
    for i, line in enumerate(content.splitlines(), start=1):
        print(f"[FRAGMENT {i:03d}] {line}")


if __name__ == "__main__":
    ft_ancient_text()


# =============================================================================
# EX1 — Archive Creation (czytanie + zapis, transformacja)
# =============================================================================
# CO: Użyj kodu z ex0. Dodaj:
#     1. Transformację: dodaj # na końcu każdej linii
#     2. Wyświetl przekształconą zawartość
#     3. Zapytaj usera o nazwę pliku do zapisu (lub empty = nie zapisuj)
#     4. Zapisz jeśli podano nazwę (tryb "w" — nadpisuje!)
# KONCEPT: Czytanie → transformacja → opcjonalny zapis.
# PLIK: ex1/ft_archive_creation.py
# AUTORYZOWANE: import sys, sys.argv, len(), open(), import typing, typing.IO,
#                io.read(), io.write(), io.close(), print(), input()
#
# ⚠️ NIE używaj `with`! Ręczne open/close.

# --- ROZWIĄZANIE (wstaw do ex1/ft_archive_creation.py) ---
import sys
from typing import IO


def ft_archive_creation() -> None:
    """Read, transform, and optionally save archive data."""
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <file>")
        return

    filename = sys.argv[1]

    # --- Czytanie (z ex0) ---
    try:
        f: IO = open(filename, "r")
    except FileNotFoundError:
        print(f"Error opening file '{filename}': "
              f"[Errno 2] No such file or directory: '{filename}'")
        return

    print(f"=== Cyber Archives Recovery & Preservation ===")
    print(f"Accessing file '{filename}'")

    lines = f.readlines()
    f.close()
    print(f"File '{filename}' closed.")

    # Wyświetl oryginał
    for i, line in enumerate(lines, start=1):
        print(f"[FRAGMENT {i:03d}] {line.rstrip()}")

    # --- Transformacja: dodaj # na końcu każdej linii ---
    print("Transform data:")
    transformed = []
    for line in lines:
        new_line = line.rstrip() + "#"
        transformed.append(new_line)
        print(new_line)

    # --- Opcjonalny zapis ---
    save_name = input("Enter new file name (or empty): ").strip()

    if save_name:
        f = open(save_name, "w")
        for line in transformed:
            f.write(line + "\n")
        f.close()
        print(f"Data saved to '{save_name}'.")
    else:
        print("Not saving data.")


if __name__ == "__main__":
    ft_archive_creation()


# =============================================================================
# EX2 — Stream Management (sys.stdin, sys.stdout, sys.stderr)
# =============================================================================
# CO: Czytaj dane od użytkownika (stdin), wypisz normalne (stdout)
#     i alerty (stderr). Pokaż że to 3 osobne kanały.
# KONCEPT: stdin/stdout/stderr to 3 strumienie znane z UNIX.
# PLIK: ex2/ft_stream_management.py
# AUTORYZOWANE: sys, sys.stdin, sys.stdout, sys.stderr, input(), print()
#
# TRZY STRUMIENIE:
#   stdin  (0) – dane WEJŚCIOWE (klawiatura, pipe z innego programu)
#   stdout (1) – dane WYJŚCIOWE (normalny output)
#   stderr (2) – BŁĘDY i ALERTY (osobno od stdout!)
#
# PO CO TO?
#   $ python3 program.py > output.txt    # tylko stdout idzie do pliku
#   $ python3 program.py 2> errors.txt   # tylko stderr idzie do pliku

# --- ROZWIĄZANIE (wstaw do ex2/ft_stream_management.py) ---
import sys


def ft_stream_management() -> None:
    """Demonstrate the three sacred data channels."""
    print("=== CYBER ARCHIVES - COMMUNICATION SYSTEM ===")

    # stdin: czytanie od użytkownika
    sys.stdout.write("Input Stream active. Enter archivist ID: ")
    sys.stdout.flush()                         # wypchnij bufor
    archivist_id = sys.stdin.readline().strip()

    sys.stdout.write("Input Stream active. Enter status report: ")
    sys.stdout.flush()
    status = sys.stdin.readline().strip()

    # stdout: normalny output
    print(f"[STANDARD] Archive status from {archivist_id}: {status}")

    # stderr: alerty (idą OSOBNYM kanałem!)
    sys.stderr.write(
        "[ALERT] System diagnostic: Communication channels verified\n"
    )

    print("[STANDARD] Data transmission complete")
    print("Three-channel communication test successful.")


if __name__ == "__main__":
    ft_stream_management()


# =============================================================================
# EX3 — Vault Security (with statement, context manager)
# =============================================================================
# CO: Użyj `with` do bezpiecznego czytania I zapisu. Pokaż że `with`
#     automatycznie zamyka plik — nawet przy błędzie.
# KONCEPT: Context manager = with. RAII = Resource Acquisition Is Initialization.
# PLIK: ex3/ft_vault_security.py
# AUTORYZOWANE: open(), read(), write(), print()
#
# JAK DZIAŁA with:
#   1. with open(...) as f:  → __enter__() — otwiera plik
#   2. # kod wewnątrz bloku
#   3. po wyjściu z bloku → __exit__() — zamyka plik ZAWSZE
#
#   Nawet jeśli w bloku jest exception → __exit__() i tak się wykona.
#   To dlatego with jest bezpieczniejsze niż ręczne open/close.

# --- ROZWIĄZANIE (wstaw do ex3/ft_vault_security.py) ---
def ft_vault_security() -> None:
    """Demonstrate secure file operations using context managers."""
    print("=== CYBER ARCHIVES - VAULT SECURITY SYSTEM ===")
    print("Initiating secure vault access...")

    # --- Bezpieczny ODCZYT z with ---
    try:
        with open("ancient_fragment.txt", "r") as vault:
            print("Vault connection established with failsafe protocols")
            print("SECURE EXTRACTION:")

            for line in vault:
                print(f"[CLASSIFIED] {line.strip()}")

        # Po wyjściu z with → plik AUTOMATYCZNIE zamknięty
        print("Vault automatically sealed upon extraction")

    except FileNotFoundError:
        print("[SECURITY] Vault not accessible — run data generator first")

    # --- Bezpieczny ZAPIS z with ---
    print("SECURE PRESERVATION:")
    with open("classified_log.txt", "w") as vault:
        vault.write("[CLASSIFIED] Quantum encryption keys recovered\n")
        vault.write("[CLASSIFIED] Archive integrity: 100%\n")
        print("[CLASSIFIED] New security protocols archived")

    # with automatycznie zamknął plik
    print("Vault automatically sealed upon completion")
    print("All vault operations completed with maximum security.")


if __name__ == "__main__":
    ft_vault_security()


# =============================================================================
# ⚠️ PDF v3.0 ma TYLKO 4 ćwiczenia (ex0-ex3).
#    Stare ex4 (Crisis Response) NIE istnieje w nowej wersji!
# =============================================================================


# =============================================================================
# ŚCIĄGA FILE I/O
# =============================================================================
#
# OTWIERANIE:
#   f = open("plik.txt", "r")      # read
#   f = open("plik.txt", "w")      # write (NADPISUJE!)
#   f = open("plik.txt", "a")      # append (dopisuje)
#   # ZAWSZE zamknij!
#   f.close()
#   # Albo (od ex3):
#   with open("plik.txt", "r") as f:  # automatyczne zamknięcie
#
# CZYTANIE:
#   content = f.read()           # cały plik → string
#   lines = f.readlines()        # lista linii
#   for line in f:               # iteracja (leniwa)
#       print(line.rstrip())
#
# PISANIE:
#   f.write("tekst\n")           # pojedyncza linia (dodaj \n sam!)
#
# sys.argv:
#   import sys
#   sys.argv[0]  # nazwa skryptu
#   sys.argv[1]  # pierwszy argument
#
# TRZY STRUMIENIE:
#   sys.stdin.readline()         # czytaj z wejścia
#   sys.stdout.write("...")      # pisz na wyjście
#   sys.stderr.write("...")      # pisz na błędy
#
# BEST PRACTICES:
#   1. OD ex3: ZAWSZE używaj `with` (nie ręczne open/close)
#   2. ex0-ex1: RĘCZNIE open/close (żeby zrozumieć dlaczego with jest lepsze)
#   3. ZAWSZE obsługuj FileNotFoundError przy czytaniu
#   4. UWAŻAJ z "w" — kasuje zawartość!
#   5. Nazwa pliku z sys.argv, nie hardcoded
#
# =============================================================================
# RESOURCES:
#   - Python file I/O: https://docs.python.org/3/tutorial/inputoutput.html
#   - with statement: https://realpython.com/python-with-statement/
#   - stdin/stdout/stderr: https://realpython.com/python-stdin-stdout-stderr/
# =============================================================================
