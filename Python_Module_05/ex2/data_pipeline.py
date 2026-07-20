from abc import ABC, abstractmethod
from typing import Any, Protocol


class DataProcessor(ABC):
    def __init__(self) -> None:
        self.storage: list[str] = []
        self.total_processed = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if len(self.storage) == 0:
            raise ValueError("No data available")

        rank = self.total_processed - len(self.storage)
        value = self.storage.pop(0)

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

    def ingest(
        self,
        data: int | float | list[int | float]
    ) -> None:
        if not self.validate(data):
            raise ValueError("Improper numeric data")

        if isinstance(data, list):
            for item in data:
                self.storage.append(str(item))
                self.total_processed += 1
        else:
            self.storage.append(str(data))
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

    def ingest(
        self,
        data: str | list[str]
    ) -> None:
        if not self.validate(data):
            raise ValueError("Improper text data")

        if isinstance(data, list):
            for item in data:
                self.storage.append(item)
                self.total_processed += 1
        else:
            self.storage.append(data)
            self.total_processed += 1


class LogProcessor(DataProcessor):
    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            for key, value in data.items():
                if (
                    not isinstance(key, str)
                    or not isinstance(value, str)
                ):
                    return False
            return True

        if isinstance(data, list):
            for entry in data:
                if not isinstance(entry, dict):
                    return False

                for key, value in entry.items():
                    if (
                        not isinstance(key, str)
                        or not isinstance(value, str)
                    ):
                        return False
            return True

        return False

    def ingest(
        self,
        data: dict[str, str]
        | list[dict[str, str]]
    ) -> None:
        if not self.validate(data):
            raise ValueError("Improper log data")

        if isinstance(data, list):
            for entry in data:
                msg = (
                    f"{entry['log_level']}: "
                    f"{entry['log_message']}"
                )
                self.storage.append(msg)
                self.total_processed += 1
        else:
            msg = (
                f"{data['log_level']}: "
                f"{data['log_message']}"
            )
            self.storage.append(msg)
            self.total_processed += 1


class ExportPlugin(Protocol):
    def process_output(
        self,
        data: list[tuple[int, str]]
    ) -> None:
        pass


class CSVExportPlugin:
    def process_output(
        self,
        data: list[tuple[int, str]]
    ) -> None:
        values = []

        for rank, value in data:
            values.append(value)

        csv_output = ",".join(values)

        print("CSV Output:")
        print(csv_output)


class JSONExportPlugin:
    def process_output(
        self,
        data: list[tuple[int, str]]
    ) -> None:
        json_parts = []

        for rank, value in data:
            json_parts.append(
                f'"item_{rank}": "{value}"'
            )

        json_output = "{"
        json_output += ", ".join(json_parts)
        json_output += "}"

        print("JSON Output:")
        print(json_output)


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
                    f"Can't process element "
                    f"in stream: {element}"
                )

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")

        if len(self.processors) == 0:
            print("No processor found, no data")
            return

        for proc in self.processors:
            name = proc.__class__.__name__
            name = name.replace("Processor", " Processor")

            print(
                f"{name}: total "
                f"{proc.total_processed} items "
                f"processed, remaining "
                f"{len(proc.storage)} on processor"
            )

    def output_pipeline(
        self,
        nb: int,
        plugin: ExportPlugin
    ) -> None:
        for proc in self.processors:
            exported: list[tuple[int, str]] = []

            for _ in range(nb):
                if len(proc.storage) == 0:
                    break

                exported.append(proc.output())

            if len(exported) > 0:
                plugin.process_output(exported)


def main() -> None:
    print("=== Code Nexus - Data Pipeline ===\n")

    print("Initialize Data Stream...")
    stream = DataStream()

    stream.print_processors_stats()

    print("\nRegistering Processors")

    numeric = NumericProcessor()
    text = TextProcessor()
    log = LogProcessor()

    stream.register_processor(numeric)
    stream.register_processor(text)
    stream.register_processor(log)

    batch1 = [
        "Hello world",
        [3.14, -1, 2.71],
        [
            {
                "log_level": "WARNING",
                "log_message":
                "Telnet access! Use ssh instead"
            },
            {
                "log_level": "INFO",
                "log_message":
                "User wil is connected"
            }
        ],
        42,
        ["Hi", "five"]
    ]

    print(
        f"\nSend first batch of data "
        f"on stream: {batch1}"
    )

    stream.process_stream(batch1)

    stream.print_processors_stats()

    print(
        "\nSend 3 processed data from "
        "each processor to a CSV plugin:"
    )

    csv_plugin = CSVExportPlugin()

    stream.output_pipeline(3, csv_plugin)

    stream.print_processors_stats()

    batch2 = [
        21,
        [
            "I love AI",
            "LLMs are wonderful",
            "Stay healthy"
        ],
        [
            {
                "log_level": "ERROR",
                "log_message":
                "500 server crash"
            },
            {
                "log_level": "NOTICE",
                "log_message":
                "Certificate expires in 10 days"
            }
        ],
        [32, 42, 64, 84, 128, 168],
        "World hello"
    ]

    print(
        f"\nSend another batch of data: "
        f"{batch2}"
    )

    stream.process_stream(batch2)

    stream.print_processors_stats()

    print(
        "\nSend 5 processed data from "
        "each processor to a JSON plugin:"
    )

    json_plugin = JSONExportPlugin()

    stream.output_pipeline(5, json_plugin)

    stream.print_processors_stats()


if __name__ == "__main__":
    main()
