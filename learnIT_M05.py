# =============================================================================
# learnIT_M05 — Code Nexus: Polymorphism (PDF v3.1)
# =============================================================================
# ⚠️ UWAGA: To jest wersja z PDF-a (v3.1). CAŁKOWICIE inna niż stary .txt (v2.0)!
#   RÓŻNICE vs stary .txt:
#     - ex0: data_processor.py (nie stream_processor.py)
#            Metody: validate/ingest/output (nie process/validate/format_output)
#            output zwraca tuple[int, str] — wyciąga dane "kawałek po kawałku"
#     - ex1: data_stream.py — DataStream orkiestruje procesory
#     - ex2: data_pipeline.py — Protocol + ExportPlugin (duck typing!)
#            CSV i JSON eksport BEZ zewnętrznych bibliotek
#     - Wszystkie builtins dozwolone (nie ograniczona lista)
#   UŻYWAJ TEGO PLIKU — jest zgodny z aktualnym PDF-em!
#
# Temat: ABC, @abstractmethod, Protocol (duck typing), method overriding,
#        polimorfizm w pipeline'ach danych.
# =============================================================================


# =============================================================================
# FUNDAMENTY POLIMORFIZMU
# =============================================================================
#
# ABC (Abstract Base Class):
#   from abc import ABC, abstractmethod
#   class Base(ABC):
#       @abstractmethod
#       def must_implement(self): ...  # dziecko MUSI to mieć
#
# PROTOCOL (Duck Typing):
#   from typing import Protocol
#   class ExportPlugin(Protocol):
#       def process_output(self, data): ...
#   # Każda klasa z process_output() pasuje — NIE potrzebuje dziedziczenia!
#
# KIEDY CO:
#   ABC      → wymuszenie implementacji (struktura, szkielet)
#   Protocol → elastyczność (plugin system, każdy może być użyty)
# =============================================================================


# =============================================================================
# EX0 — Data Processor Foundation (ABC, validate/ingest/output)
# =============================================================================
# CO: Stwórz abstrakcyjny DataProcessor z validate(), ingest(), output().
#     3 konkretne procesory: NumericProcessor, TextProcessor, LogProcessor.
# KONCEPT: ABC z @abstractmethod. ingest() przechowuje dane, output() je wyciąga.
# PLIK: ex0/data_processor.py
# AUTORYZOWANE: builtins, standard types, import typing, import abc
#
# ⚠️ KLUCZOWA ARCHITEKTURA (inna niż stara wersja!):
#   DataProcessor (ABC):
#     @abstractmethod validate(self, data: Any) -> bool
#     @abstractmethod ingest(self, data: Any) -> None  # zmienna sygnatura w dzieciach!
#     output(self) -> tuple[int, str]                  # NIE abstrakcyjna, wspólna
#
#   ingest() → przechowuje dane wewnętrznie (w liście/kolejce)
#   output() → wyciąga JEDEN element. Zwraca (ile_zostało, string_lub_empty)
#              Jeśli pusto → (0, "")
#
#   NumericProcessor: ingest przyjmuje int | float | list[int|float]
#   TextProcessor:    ingest przyjmuje str | list[str]
#   LogProcessor:     ingest przyjmuje dict[str,str] | list[dict[str,str]]
#                     i konwertuje na "KEY: VALUE"

# --- ROZWIĄZANIE (wstaw do ex0/data_processor.py) ---
from abc import ABC, abstractmethod
from typing import Any, List, Dict


class DataProcessor(ABC):
    """Abstract base class for all data processors."""

    def __init__(self) -> None:
        self._storage: List[str] = []    # wewnętrzny magazyn (stringi)

    @abstractmethod
    def validate(self, data: Any) -> bool:
        """Check if data is appropriate for this processor."""
        ...

    @abstractmethod
    def ingest(self, data: Any) -> None:
        """
        Ingest data into internal storage.
        Signature VARIES per subclass (they accept different types).
        """
        ...

    def output(self) -> tuple[int, str]:
        """
        Extract ONE item from storage (FIFO).
        Returns:
            (remaining_count, item_string) or (0, "") if empty
        """
        if not self._storage:
            return (0, "")
        item = self._storage.pop(0)       # pobierz pierwszy
        return (len(self._storage), item)


class NumericProcessor(DataProcessor):
    """Process numeric data: int, float, or lists of them."""

    def validate(self, data: Any) -> bool:
        """Check if data is int, float, or list of int/float."""
        if isinstance(data, (int, float)):
            return True
        if isinstance(data, list):
            return all(isinstance(x, (int, float)) for x in data)
        return False

    def ingest(self, data: int | float | List[int | float]) -> None:
        """
        Convert numbers to strings and store.
        Raises TypeError if data is invalid.
        """
        if isinstance(data, (int, float)):
            self._storage.append(str(data))
        elif isinstance(data, list):
            for x in data:
                if not isinstance(x, (int, float)):
                    raise TypeError(f"Expected number, got {type(x).__name__}")
                self._storage.append(str(x))
        else:
            raise TypeError(
                f"Expected int/float/list, got {type(data).__name__}"
            )


class TextProcessor(DataProcessor):
    """Process text data: str or lists of str."""

    def validate(self, data: Any) -> bool:
        """Check if data is str or list of str."""
        if isinstance(data, str):
            return True
        if isinstance(data, list):
            return all(isinstance(x, str) for x in data)
        return False

    def ingest(self, data: str | List[str]) -> None:
        """Store strings in internal storage."""
        if isinstance(data, str):
            self._storage.append(data)
        elif isinstance(data, list):
            for x in data:
                if not isinstance(x, str):
                    raise TypeError(f"Expected str, got {type(x).__name__}")
                self._storage.append(x)
        else:
            raise TypeError(
                f"Expected str or list, got {type(data).__name__}"
            )


class LogProcessor(DataProcessor):
    """
    Process log data: dict with string keys/values, or list of such dicts.
    Converts dict to "KEY: VALUE" format.
    """

    def validate(self, data: Any) -> bool:
        """Check if data is dict[str,str] or list of such dicts."""
        if isinstance(data, dict):
            return all(
                isinstance(k, str) and isinstance(v, str)
                for k, v in data.items()
            )
        if isinstance(data, list):
            return all(
                isinstance(d, dict)
                and all(isinstance(k, str) and isinstance(v, str)
                        for k, v in d.items())
                for d in data
            )
        return False

    def ingest(self, data: Dict[str, str] | List[Dict[str, str]]) -> None:
        """Convert log dicts to 'KEY: VALUE' strings and store."""
        if isinstance(data, dict):
            for key, value in data.items():
                if not isinstance(key, str) or not isinstance(value, str):
                    raise TypeError("Log dict must have string keys and values")
                self._storage.append(f"{key}: {value}")
        elif isinstance(data, list):
            for d in data:
                if not isinstance(d, dict):
                    raise TypeError("Expected list of dicts")
                for key, value in d.items():
                    self._storage.append(f"{key}: {value}")
        else:
            raise TypeError(
                f"Expected dict or list of dicts, got {type(data).__name__}"
            )


if __name__ == "__main__":
    print("=== Code Nexus - Data Processor Foundation ===\n")

    # Test NumericProcessor
    num = NumericProcessor()
    print("Testing NumericProcessor:")
    print(f"validate([1, 2.5, 3]): {num.validate([1, 2.5, 3])}")
    print(f"validate('abc'): {num.validate('abc')}")
    num.ingest([3.14, -1, 2.71])
    num.ingest(42)
    count, val = num.output()
    print(f"output → ({count}, '{val}')")
    count, val = num.output()
    print(f"output → ({count}, '{val}')")

    # Test TextProcessor
    text = TextProcessor()
    print("\nTesting TextProcessor:")
    print(f"validate('hello'): {text.validate('hello')}")
    print(f"validate(42): {text.validate(42)}")
    text.ingest("Hello world")
    text.ingest(["Hi", "five"])
    count, val = text.output()
    print(f"output → ({count}, '{val}')")

    # Test LogProcessor
    log = LogProcessor()
    print("\nTesting LogProcessor:")
    test_dicts = [
        {"log_level": "WARNING",
         "log_message": "Telnet access! Use ssh instead"},
        {"log_level": "INFO",
         "log_message": "User wil is connected"},
    ]
    print(f"validate(test_dicts): {log.validate(test_dicts)}")
    log.ingest(test_dicts)
    count, val = log.output()
    print(f"output → ({count}, '{val}')")

    print("\nFoundation ready. Nexus awaiting streams.")


# =============================================================================
# EX1 — Polymorphic Data Stream (DataStream orkiestruje procesory)
# =============================================================================
# CO: Stwórz DataStream który przyjmuje mieszane dane i rozsyła je
#     do odpowiednich procesorów. Polimorfizm w akcji.
# KONCEPT: DataStream używa validate() każdego procesora żeby zdecydować
#          który ma przetworzyć dane. Wszystkie mają ten sam interfejs.
# PLIK: ex1/data_stream.py
# AUTORYZOWANE: builtins, standard types, import typing, import abc
#
# ARCHITEKTURA DataStream:
#   process_stream(data) → dla każdego elementu: sprawdź validate() każdego
#     procesora, pierwszy który zwróci True → ingest()
#   print_processors_stats() → ile itemów każdy procesor przetworzył

# --- ROZWIĄZANIE (wstaw do ex1/data_stream.py) ---
from abc import ABC, abstractmethod
from typing import Any, List, Dict


# --- Procesory (z ex0) ---
class DataProcessor(ABC):
    def __init__(self) -> None:
        self._storage: List[str] = []
        self.total_processed: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool: ...

    @abstractmethod
    def ingest(self, data: Any) -> None: ...

    def output(self) -> tuple[int, str]:
        if not self._storage:
            return (0, "")
        item = self._storage.pop(0)
        return (len(self._storage), item)


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        return isinstance(data, (int, float))

    def ingest(self, data: int | float) -> None:
        if not isinstance(data, (int, float)):
            raise TypeError(f"Expected number, got {type(data).__name__}")
        self._storage.append(str(data))
        self.total_processed += 1


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        return isinstance(data, str)

    def ingest(self, data: str) -> None:
        if not isinstance(data, str):
            raise TypeError(f"Expected str, got {type(data).__name__}")
        self._storage.append(data)
        self.total_processed += 1


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        return isinstance(data, dict)

    def ingest(self, data: Dict[str, str]) -> None:
        if not isinstance(data, dict):
            raise TypeError("Expected dict")
        for key, value in data.items():
            self._storage.append(f"{key}: {value}")
        self.total_processed += 1


# --- DataStream — orkiestrator ---
class DataStream:
    """
    Receives mixed data and distributes it to appropriate processors.
    Uses polymorphism: doesn't care WHICH processor, just that it has
    validate() and ingest().
    """

    def __init__(self) -> None:
        self.processors: List[DataProcessor] = []

    def register_processor(self, processor: DataProcessor) -> None:
        """Add a processor to the stream."""
        self.processors.append(processor)

    def process_stream(self, data: List[Any]) -> None:
        """
        For each item in data, find the first processor that validates it
        and ingest it there.
        """
        for item in data:
            # Jeśli item jest listą — rozpakuj i przetwórz każdy element
            if isinstance(item, list):
                self.process_stream(item)
                continue

            for proc in self.processors:
                if proc.validate(item):
                    try:
                        proc.ingest(item)
                    except TypeError:
                        pass  # skip invalid data
                    break  # pierwszy pasujący procesor

    def print_processors_stats(self) -> None:
        """Display statistics for all registered processors."""
        print("== DataStream statistics ==")
        if not self.processors:
            print("No processor found, no data")
            return
        for proc in self.processors:
            remaining = len(proc._storage)
            print(f"{type(proc).__name__}: total {proc.total_processed} items "
                  f"processed, remaining {remaining} on processor")


if __name__ == "__main__":
    print("=== Code Nexus - Polymorphic Data Stream ===\n")

    # 1. Stwórz DataStream
    stream = DataStream()
    stream.print_processors_stats()

    # 2. Zarejestruj procesory
    print("\nRegistering Processors")
    stream.register_processor(NumericProcessor())
    stream.register_processor(TextProcessor())
    stream.register_processor(LogProcessor())

    # 3. Przyślij mieszane dane
    mixed_data = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {"log_level": "WARNING",
             "log_message": "Telnet access! Use ssh instead"},
            {"log_level": "INFO",
             "log_message": "User wil is connected"},
        ],
        42,
        ["Hi", "five"],
    ]

    print("Send first batch of data on stream:", mixed_data)
    stream.process_stream(mixed_data)
    stream.print_processors_stats()

    print("\nAll streams processed. Nexus throughput optimal.")


# =============================================================================
# EX2 — Data Pipeline (Protocol, ExportPlugin, output_pipeline)
# =============================================================================
# CO: Rozbuduj DataStream o output_pipeline(). Użyj Protocol do pluginów
#     eksportu (CSV, JSON). Duck typing!
# KONCEPT: Protocol = "ma metodę process_output() → może być pluginem".
# PLIK: ex2/data_pipeline.py
# AUTORYZOWANE: builtins, standard types, import typing, import abc
#
# ARCHITEKTURA:
#   ExportPlugin (Protocol)        ← interfejs przez duck typing
#     def process_output(self, data: List[tuple[int, str]]) -> None:
#
#   class CSVPlugin:               ← implementuje Protocol (BEZ dziedziczenia!)
#       def process_output(self, data): ...
#
#   class JSONPlugin:
#       def process_output(self, data): ...
#
#   DataStream.output_pipeline(nb, plugin):
#       Wyciąga nb elementów z KAŻDEGO procesora i przekazuje do plugin.

# --- ROZWIĄZANIE (wstaw do ex2/data_pipeline.py) ---
from abc import ABC, abstractmethod
from typing import Any, List, Dict, Protocol


# --- Protocol: Duck typing dla pluginów eksportu ---
class ExportPlugin(Protocol):
    """Any class with process_output() can be an export plugin."""

    def process_output(self, data: List[tuple[int, str]]) -> None:
        """
        Export processed data.
        data: list of (remaining_count, item_string) from processor outputs
        """
        ...


# --- Procesory (z ex0/ex1) ---
class DataProcessor(ABC):
    def __init__(self) -> None:
        self._storage: List[str] = []
        self.total_processed: int = 0
        self._item_counter: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool: ...

    @abstractmethod
    def ingest(self, data: Any) -> None: ...

    def output(self) -> tuple[int, str]:
        if not self._storage:
            return (0, "")
        self._item_counter += 1
        item = self._storage.pop(0)
        return (len(self._storage), item)


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        return isinstance(data, (int, float))

    def ingest(self, data: int | float) -> None:
        if not isinstance(data, (int, float)):
            raise TypeError(f"Expected number, got {type(data).__name__}")
        self._storage.append(str(data))
        self.total_processed += 1


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        return isinstance(data, str)

    def ingest(self, data: str) -> None:
        if not isinstance(data, str):
            raise TypeError(f"Expected str, got {type(data).__name__}")
        self._storage.append(data)
        self.total_processed += 1


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        return isinstance(data, dict)

    def ingest(self, data: Dict[str, str]) -> None:
        if not isinstance(data, dict):
            raise TypeError("Expected dict")
        for key, value in data.items():
            self._storage.append(f"{key}: {value}")
        self.total_processed += 1


# --- Pluginy eksportu (Protocol — duck typing) ---
class CSVPlugin:
    """Export data as CSV strings. NO inheritance from ExportPlugin!"""

    def process_output(self, data: List[tuple[int, str]]) -> None:
        """Format list of (remaining, item) tuples as CSV."""
        values = [item for _, item in data if item]
        csv_line = ",".join(values)
        print(f"CSV Output:\n{csv_line}")


class JSONPlugin:
    """Export data as JSON-like strings. NO inheritance from ExportPlugin!"""

    def process_output(self, data: List[tuple[int, str]]) -> None:
        """Format list of (remaining, item) tuples as JSON."""
        obj = {}
        for i, (_, item) in enumerate(data):
            if item:
                obj[f"item_{i + 1}"] = item
        # Ręczne tworzenie JSON stringa (bez import json)
        parts = [f'"{k}": "{v}"' for k, v in obj.items()]
        json_str = "{" + ", ".join(parts) + "}"
        print(f"JSON Output:\n{json_str}")


# --- DataStream z output_pipeline ---
class DataStream:
    """Polymorphic data stream with export pipeline support."""

    def __init__(self) -> None:
        self.processors: List[DataProcessor] = []

    def register_processor(self, processor: DataProcessor) -> None:
        self.processors.append(processor)

    def process_stream(self, data: List[Any]) -> None:
        """Distribute mixed data to appropriate processors."""
        for item in data:
            if isinstance(item, list):
                self.process_stream(item)
                continue
            for proc in self.processors:
                if proc.validate(item):
                    try:
                        proc.ingest(item)
                    except TypeError:
                        pass
                    break

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        """
        Extract nb items from EACH processor and export via plugin.
        Uses duck typing: any object with process_output() works!
        """
        for proc in self.processors:
            items: List[tuple[int, str]] = []
            for _ in range(nb):
                result = proc.output()
                items.append(result)
                if result[0] == 0:  # no more items
                    break
            plugin.process_output(items)

    def print_processors_stats(self) -> None:
        """Display statistics."""
        print("== DataStream statistics ==")
        if not self.processors:
            print("No processor found, no data")
            return
        for proc in self.processors:
            print(f"{type(proc).__name__}: total {proc.total_processed} items "
                  f"processed, remaining {len(proc._storage)} on processor")


if __name__ == "__main__":
    print("=== Code Nexus - Data Pipeline ===\n")

    # 1. Inicjalizacja
    print("Initialize Data Stream...")
    stream = DataStream()
    stream.print_processors_stats()

    # 2. Rejestracja procesorów
    print("\nRegistering Processors")
    stream.register_processor(NumericProcessor())
    stream.register_processor(TextProcessor())
    stream.register_processor(LogProcessor())

    # 3. Pierwsza partia danych
    batch1 = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {"log_level": "WARNING",
             "log_message": "Telnet access! Use ssh instead"},
            {"log_level": "INFO",
             "log_message": "User wil is connected"},
        ],
        42,
        ["Hi", "five"],
    ]
    print("\nSend first batch of data on stream:", batch1)
    stream.process_stream(batch1)
    stream.print_processors_stats()

    # 4. CSV Export
    print("\nSend 3 processed data from each processor to a CSV plugin:")
    csv_plugin = CSVPlugin()
    stream.output_pipeline(3, csv_plugin)
    stream.print_processors_stats()

    # 5. Druga partia danych
    batch2 = [
        21,
        ["I love AI", "LLMs are wonderful", "Stay healthy"],
        [
            {"log_level": "ERROR",
             "log_message": "500 server crash"},
            {"log_level": "NOTICE",
             "log_message": "Certificate expires in 10 days"},
        ],
        [32, 42, 64, 84, 128, 168],
        "World hello",
    ]
    print("\nSend another batch of data:", batch2)
    stream.process_stream(batch2)
    stream.print_processors_stats()

    # 6. JSON Export
    print("\nSend 5 processed data from each processor to a JSON plugin:")
    json_plugin = JSONPlugin()
    stream.output_pipeline(5, json_plugin)

    print("\nNexus Pipeline complete. All systems operational.")


# =============================================================================
# ŚCIĄGA POLIMORFIZM (PDF v3.1)
# =============================================================================
#
# ABC + @abstractmethod:
#   class Base(ABC):
#       @abstractmethod
#       def validate(self, data): ...   # MUSI być zaimplementowane
#   Base()  # TypeError! Nie można instancjonować klasy abstrakcyjnej
#
# METHOD OVERRIDING:
#   class Child(Base):
#       def validate(self, data):       # override — inna implementacja
#           return isinstance(data, int)
#
# PROTOCOL (Duck Typing):
#   class ExportPlugin(Protocol):
#       def process_output(self, data): ...
#   # Każda klasa z process_output() pasuje — NIE potrzebuje dziedziczenia!
#   # "If it looks like a duck and quacks like a duck..."
#
# POLIMORFIZM W PRAKTYCE:
#   for proc in processors:          # processors może mieć różne typy
#       if proc.validate(item):      # każdy ma validate(), ale inne kryteria
#           proc.ingest(item)        # każdy ma ingest(), ale inaczej przetwarza
#
# KIEDY CZEGO UŻYWAĆ:
#   ABC      → szkielet systemu, wymuszenie metod (DataProcessor)
#   Protocol → plugin system, elastyczność (ExportPlugin)
#   Override → zmiana zachowania w podklasach
#
# =============================================================================
# RESOURCES:
#   - ABC docs: https://docs.python.org/3/library/abc.html
#   - Protocol (PEP 544): https://peps.python.org/pep-0544/
#   - Real Python polymorphism: https://realpython.com/python-polymorphism/
#   - mypy type checking: https://mypy.readthedocs.io/
# =============================================================================
