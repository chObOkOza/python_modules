from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    def __init__(self) -> None:
        self._data: list[tuple[int, str]] = []
        self._next_rank: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool: ...

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if not self._data:
            raise IndexError("No data available")

        return self._data.pop(0)

    @property
    def total_processed(self) -> int:
        return self._next_rank

    @property
    def remaining(self) -> int:
        return len(self._data)

    @property
    def name(self) -> str:
        return self.__class__.__name__.replace("Processor", " Processor")


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            for item in data:
                if not isinstance(item, (int, float)):
                    return False
            return True

        return isinstance(data, (int, float))

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")

        if isinstance(data, list):
            values = data
        else:
            values = [data]

        for value in values:
            self._data.append((self._next_rank, str(value)))
            self._next_rank += 1


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            for item in data:
                if not isinstance(item, str):
                    return False
            return True

        return isinstance(data, str)

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")

        if isinstance(data, list):
            values = data
        else:
            values = [data]

        for value in values:
            self._data.append((self._next_rank, value))
            self._next_rank += 1


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, list):
            for entry in data:
                if not isinstance(entry, dict):
                    return False
                for key, value in entry.items():
                    if not isinstance(key, str) or not isinstance(value, str):
                        return False
            return True

        if isinstance(data, dict):
            for key, value in data.items():
                if not isinstance(key, str) or not isinstance(value, str):
                    return False
            return True

        return False

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")
        if isinstance(data, list):
            entries = data
        else:
            entries = [data]

        for entry in entries:
            if "log_level" in entry and "log_message" in entry:
                text = f"{entry['log_level']}: {entry['log_message']}"
            else:
                text = str(entry)

            self._data.append((self._next_rank, text))
            self._next_rank += 1


class DataStream:
    def __init__(self) -> None:
        self._processors: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        self._processors.append(proc)

    def register_processor_data(self) -> None:
        pass

    def process_stream(self, stream: list[Any]) -> None:
        for element in stream:
            handled = False

            for processor in self._processors:
                if processor.validate(element):
                    processor.ingest(element)
                    handled = True
                    break

            if not handled:
                print(f"DataStream error - Can't process element in stream {element}")

    def print_processors_stats(self) -> None:
        print("== Datasteam statistic ==")

        if not self._processors:
            print("No processor foundm no data")
            return

        for processor in self._processors:
            print(
                f"{processor.name}: total {processor.total_processed} "
                f"items processed, remaining {processor.remaining} "
                "on processor"
            )


if __name__ == "__main__":
    stream = DataStream()
    stream.print_processors_stats()

    numeric = NumericProcessor()
    text = TextProcessor()
    logs = LogProcessor()

    stream.register_processor(numeric)
    stream.register_processor(text)
    stream.register_processor(logs)

    data = [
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

    stream.process_stream(data)
    stream.print_processors_stats()

    print("\nConsume: Numeric 3, Text 2, Log 1")

    for _ in range(3):
        numeric.output()

    for _ in range(2):
        text.output()

    logs.output()

    stream.print_processors_stats()
