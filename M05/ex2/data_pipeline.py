from abc import ABC, abstractmethod
from typing import Any, Protocol


OutputItem = tuple[int, str]
LogEntry = dict[str, str]


class DataProcessor(ABC):
    """Common interface for all data processors."""

    def __init__(self) -> None:
        self._data: list[OutputItem] = []
        self._next_rank: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        """Return True when data is valid for this processor."""

    @abstractmethod
    def ingest(self, data: Any) -> None:
        """Validate and store data."""

    def output(self) -> OutputItem:
        """Remove and return the oldest value and its processing rank."""
        if not self._data:
            raise IndexError("No data available")
        return self._data.pop(0)

    @property
    def total_processed(self) -> int:
        """Return the number of values ingested over the lifetime."""
        return self._next_rank

    @property
    def remaining(self) -> int:
        """Return the number of values waiting to be extracted."""
        return len(self._data)

    @property
    def name(self) -> str:
        """Return a human-readable processor name."""
        return self.__class__.__name__.replace("Processor", " Processor")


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

    def ingest(self, data: LogEntry | list[LogEntry]) -> None:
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


class ExportPlugin(Protocol):
    """Structural interface for output export plugins."""

    def process_output(self, data: list[OutputItem]) -> None:
        """Export a batch of ranked processor output."""
        ...


class DataStream:
    """Route input values to processors and export their output."""

    def __init__(self) -> None:
        self._processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        """Register a processor for stream routing."""
        self._processors.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        """Send each element to the first processor that validates it."""
        for element in stream:
            handled = False

            for processor in self._processors:
                if processor.validate(element):
                    processor.ingest(element)
                    handled = True
                    break

            if not handled:
                print(
                    "DataStream error - Can't process element in stream: "
                    f"{element}"
                )

    def print_processors_stats(self) -> None:
        """Print cumulative and remaining item counts."""
        print("== DataStream statistics ==")

        if not self._processors:
            print("No processor found, no data")
            return

        for processor in self._processors:
            print(
                f"{processor.name}: total {processor.total_processed} "
                f"items processed, remaining {processor.remaining} "
                "on processor"
            )

    def output_pipeline(self, nb: int, plugin: ExportPlugin) -> None:
        """Consume up to nb items and export each batch."""
        if nb < 0:
            raise ValueError("Number of items must not be negative")

        for processor in self._processors:
            batch: list[OutputItem] = []

            for _ in range(nb):
                if processor.remaining == 0:
                    break
                batch.append(processor.output())

            if batch:
                plugin.process_output(batch)


class CSVExportPlugin:
    """Export processor output as comma-separated values."""

    def process_output(self, data: list[OutputItem]) -> None:
        print("CSV Output:")
        values = [_csv_escape(value) for _, value in data]
        print(",".join(values))


class JSONExportPlugin:
    """Export processor output as a JSON object keyed by rank."""

    def process_output(self, data: list[OutputItem]) -> None:
        print("JSON Output:")
        fields = [
            f'"item_{rank}": {_json_quote(value)}'
            for rank, value in data
        ]
        print("{" + ", ".join(fields) + "}")


def _csv_escape(value: str) -> str:
    """Escape one value so the result is valid CSV."""
    if any(character in value for character in (",", '"', "\n", "\r")):
        return '"' + value.replace('"', '""') + '"'
    return value


def _json_quote(value: str) -> str:
    """Quote and escape a string without importing the json module."""
    escaped: list[str] = ['"']
    for character in value:
        if character == '"':
            escaped.append('\\"')
        elif character == "\\":
            escaped.append("\\\\")
        elif character == "\b":
            escaped.append("\\b")
        elif character == "\f":
            escaped.append("\\f")
        elif character == "\n":
            escaped.append("\\n")
        elif character == "\r":
            escaped.append("\\r")
        elif character == "\t":
            escaped.append("\\t")
        elif ord(character) < 32:
            escaped.append(f"\\u{ord(character):04x}")
        else:
            escaped.append(character)
    escaped.append('"')
    return "".join(escaped)


def main() -> None:
    """Run the complete data pipeline demonstration."""
    print("=== Code Nexus - Data Pipeline ===")

    stream = DataStream()
    print("\nInitialize Data Stream...")
    stream.print_processors_stats()

    print("\nRegistering Processors")
    numeric = NumericProcessor()
    text = TextProcessor()
    logs = LogProcessor()
    stream.register_processor(numeric)
    stream.register_processor(text)
    stream.register_processor(logs)

    first_batch: list[Any] = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {
                "log_level": "WARNING",
                "log_message": "Telnet access! Use ssh instead",
            },
            {
                "log_level": "INFO",
                "log_message": "User wil is connected",
            },
        ],
        42,
        ["Hi", "five"],
    ]

    print("\nSend first batch of data on stream:")
    stream.process_stream(first_batch)
    stream.print_processors_stats()

    print("\nSend 3 processed data from each processor to a CSV plugin:")
    stream.output_pipeline(3, CSVExportPlugin())
    stream.print_processors_stats()

    second_batch: list[Any] = [
        21,
        ["I love AI", "LLMs are wonderful", "Stay healthy"],
        [
            {
                "log_level": "ERROR",
                "log_message": "500 server crash",
            },
            {
                "log_level": "NOTICE",
                "log_message": "Certificate expires in 10 days",
            },
        ],
        [32, 42, 64, 84, 128, 168],
        "World hello",
    ]

    print("\nSend another batch of data:")
    stream.process_stream(second_batch)
    stream.print_processors_stats()

    print("\nSend 5 processed data from each processor to a JSON plugin:")
    stream.output_pipeline(5, JSONExportPlugin())
    stream.print_processors_stats()


if __name__ == "__main__":
    main()
