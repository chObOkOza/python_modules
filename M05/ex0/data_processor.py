from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    """Common interface for all data processors."""

    def __init__(self) -> None:
        self._data: list[tuple[int, str]] = []
        self._next_rank: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        """Return True when data is valid for this processor."""

    @abstractmethod
    def ingest(self, data: Any) -> None:
        """Validate and store data."""

    def output(self) -> tuple[int, str]:
        """Remove and return the oldest value and its processing rank."""
        if not self._data:
            raise IndexError("No data available")
        return self._data.pop(0)


class NumericProcessor(DataProcessor):
    """Process integers, floats, and lists containing both."""

    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            return all(isinstance(item, (int, float))
                       and not isinstance(item, bool)
                       for item in data)
        return isinstance(data, (int, float)) and not isinstance(data, bool)

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")

        values = data if isinstance(data, list) else [data]
        for value in values:
            self._data.append((self._next_rank, str(value)))
            self._next_rank += 1


class TextProcessor(DataProcessor):
    """Process strings and lists of strings."""

    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            return all(isinstance(item, str) for item in data)
        return isinstance(data, str)

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")

        values = data if isinstance(data, list) else [data]
        for value in values:
            self._data.append((self._next_rank, value))
            self._next_rank += 1


class LogProcessor(DataProcessor):
    """Process log dictionaries and lists of log dictionaries."""

    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            return all(self._is_valid_entry(entry) for entry in data)
        return self._is_valid_entry(data)

    @staticmethod
    def _is_valid_entry(data: Any) -> bool:
        if not isinstance(data, dict):
            return False
        return all(
            isinstance(key, str) and isinstance(value, str)
            for key, value in data.items()
        )

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")

        entries = data if isinstance(data, list) else [data]
        for entry in entries:
            if "log_level" in entry and "log_message" in entry:
                text = f"{entry['log_level']}: {entry['log_message']}"
            else:
                text = str(entry)
            self._data.append((self._next_rank, text))
            self._next_rank += 1


def main() -> None:
    """Run the required processors demonstration."""
    print("=== Code Nexus - Data Processor ===")

    print("\nTesting Numeric Processor...")
    numeric = NumericProcessor()
    print(f"  Trying to validate input 42: {numeric.validate(42)}")
    print(f"  Trying to validate input 'Hello': "
          f"{numeric.validate('Hello')}")
    print("  Invalid ingestion without prior validation:")
    try:
        numeric.ingest("foo")  # type: ignore[arg-type]
    except ValueError as error:
        print(f"  Got exception: {error}")

    print("  Processing data: [1, 2, 3, 4, 5]")
    numeric.ingest([1, 2, 3, 4, 5])
    print("  Extracting 3 values...")
    for _ in range(3):
        rank, value = numeric.output()
        print(f"  Numeric value {rank}: {value}")

    print("\nTesting Text Processor...")
    text = TextProcessor()
    print(f"  Trying to validate input 42: {text.validate(42)}")
    print("  Processing data: ['Hello', 'Nexus', 'World']")
    text.ingest(["Hello", "Nexus", "World"])
    rank, value = text.output()
    print(f"  Text value {rank}: {value}")

    print("\nTesting Log Processor...")
    logs = LogProcessor()
    print(f"  Trying to validate input 'Hello': {logs.validate('Hello')}")
    entries = [
        {"log_level": "NOTICE", "log_message": "Connection to server"},
        {"log_level": "ERROR", "log_message": "Unauthorized access!!"},
    ]
    print(f"  Processing data: {entries}")
    logs.ingest(entries)
    print("  Extracting 2 values...")
    for _ in range(2):
        rank, value = logs.output()
        print(f"  Log entry {rank}: {value}")


if __name__ == "__main__":
    main()
