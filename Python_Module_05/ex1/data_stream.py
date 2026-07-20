from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    def __init__(self) -> None:
        self.data: list[str] = []
        self.rank: int = 0
        self.total_processed: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if len(self.data) == 0:
            raise Exception("No data available")

        value = self.data.pop(0)
        rank = self.rank
        self.rank += 1

        return (rank, value)


class NumericProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, (int, float)):
            return True

        if isinstance(data, list):
            for item in data:
                if not isinstance(item, (int, float)):
                    return False
            return True

        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        if not self.validate(data):
            raise Exception("Improper numeric data")

        if isinstance(data, list):
            for item in data:
                self.data.append(str(item))
                self.total_processed += 1
        else:
            self.data.append(str(data))
            self.total_processed += 1


class TextProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True

        if isinstance(data, list):
            for item in data:
                if not isinstance(item, str):
                    return False
            return True

        return False

    def ingest(self, data: str | list[str]) -> None:
        if not self.validate(data):
            raise Exception("Improper text data")

        if isinstance(data, list):
            for item in data:
                self.data.append(item)
                self.total_processed += 1
        else:
            self.data.append(data)
            self.total_processed += 1


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            return self._valid_dict(data)

        if isinstance(data, list):
            for item in data:
                if not isinstance(item, dict):
                    return False

                if not self._valid_dict(item):
                    return False

            return True

        return False

    def _valid_dict(self, data: dict[Any, Any]) -> bool:
        for key, value in data.items():
            if not isinstance(key, str):
                return False

            if not isinstance(value, str):
                return False

        return True

    def ingest(
        self,
        data: dict[str, str] | list[dict[str, str]]
    ) -> None:
        if not self.validate(data):
            raise Exception("Improper log data")

        if isinstance(data, list):
            for item in data:
                log = (
                    f"{item['log_level']}: "
                    f"{item['log_message']}"
                )
                self.data.append(log)
                self.total_processed += 1
        else:
            log = (
                f"{data['log_level']}: "
                f"{data['log_message']}"
            )
            self.data.append(log)
            self.total_processed += 1


class DataStream:
    def __init__(self) -> None:
        self.processors: list[DataProcessor] = []

    def register_processor(
        self,
        proc: DataProcessor
    ) -> None:
        self.processors.append(proc)

    def process_stream(
        self,
        stream: list[Any]
    ) -> None:
        for element in stream:
            processed = False

            for proc in self.processors:
                if proc.validate(element):
                    proc.ingest(element)
                    processed = True
                    break

            if not processed:
                print(
                    "DataStream error - "
                    f"Can't process element in stream: "
                    f"{element}"
                )

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")

        if len(self.processors) == 0:
            print("No processor found, no data")
            return

        for proc in self.processors:
            name = proc.__class__.__name__

            print(
                f"{name}: total "
                f"{proc.total_processed} items processed, "
                f"remaining {len(proc.data)} on processor"
            )


def main() -> None:
    print("=== Code Nexus - Data Stream ===\n")

    stream = DataStream()

    print("Initialize Data Stream...")
    stream.print_processors_stats()

    numeric = NumericProcessor()

    print("\nRegistering Numeric Processor")
    stream.register_processor(numeric)

    batch = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {
                "log_level": "WARNING",
                "log_message": "Telnet access! Use ssh instead"
            },
            {
                "log_level": "INFO",
                "log_message": "User wil is connected"
            }
        ],
        42,
        ["Hi", "five"]
    ]

    print(f"\nSend first batch of data on stream: {batch}")
    stream.process_stream(batch)

    stream.print_processors_stats()

    text = TextProcessor()
    log = LogProcessor()

    print("\nRegistering other data processors")

    stream.register_processor(text)
    stream.register_processor(log)

    print("\nSend the same batch again")
    stream.process_stream(batch)

    stream.print_processors_stats()

    print(
        "\nConsume some elements from the "
        "data processors: Numeric 3, Text 2, Log 1"
    )

    for _ in range(3):
        print(f"Numeric -> {numeric.output()}")

    for _ in range(2):
        print(f"Text -> {text.output()}")

    for _ in range(1):
        print(f"Log -> {log.output()}")

    stream.print_processors_stats()


if __name__ == "__main__":
    main()
