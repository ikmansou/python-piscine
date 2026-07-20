from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):
    def __init__(self) -> None:
        self.storage: list[str] = []
        self.rank: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool:
        pass

    @abstractmethod
    def ingest(self, data: Any) -> None:
        pass

    def output(self) -> tuple[int, str]:
        if len(self.storage) == 0:
            raise Exception("No data available")

        current_rank = self.rank - len(self.storage)
        value = self.storage.pop(0)

        return (current_rank, value)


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

        if isinstance(data, (int, float)):
            self.storage.append(str(data))
            self.rank += 1
            return

        for item in data:
            self.storage.append(str(item))
            self.rank += 1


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

        if isinstance(data, str):
            self.storage.append(data)
            self.rank += 1
            return

        for item in data:
            self.storage.append(item)
            self.rank += 1


class LogProcessor(DataProcessor):
    def is_valid_dict(self, data: dict[Any, Any]) -> bool:
        for key, value in data.items():
            if not isinstance(key, str):
                return False

            if not isinstance(value, str):
                return False

        return True

    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            if "log_level" not in data:
                return False

            if "log_message" not in data:
                return False

            return self.is_valid_dict(data)

        if isinstance(data, list):
            for item in data:
                if not isinstance(item, dict):
                    return False

                if "log_level" not in item:
                    return False

                if "log_message" not in item:
                    return False

                if not self.is_valid_dict(item):
                    return False

            return True

        return False

    def ingest(
        self,
        data: dict[str, str] | list[dict[str, str]]
    ) -> None:
        if not self.validate(data):
            raise Exception("Improper log data")

        if isinstance(data, dict):
            message = (
                f"{data['log_level']}: "
                f"{data['log_message']}"
            )
            self.storage.append(message)
            self.rank += 1
            return

        for item in data:
            message = (
                f"{item['log_level']}: "
                f"{item['log_message']}"
            )
            self.storage.append(message)
            self.rank += 1


def main() -> None:
    print("=== Code Nexus - Data Processor ===\n")

    numeric = NumericProcessor()
    text = TextProcessor()
    log = LogProcessor()

    print("Testing Numeric Processor...")
    print(
        f"Trying to validate input '42': "
        f"{numeric.validate(42)}"
    )
    print(
        f"Trying to validate input 'Hello': "
        f"{numeric.validate('Hello')}"
    )

    print(
        "Test invalid ingestion of string "
        "'foo' without prior validation:"
    )

    try:
        numeric.ingest("foo")
    except Exception as e:
        print(f"Got exception: {e}")

    print("Processing data: [1, 2, 3, 4, 5]")
    numeric.ingest([1, 2, 3, 4, 5])

    print("Extracting 3 values...")

    for _ in range(3):
        rank, value = numeric.output()
        print(f"Numeric value {rank}: {value}")

    print("\nTesting Text Processor...")
    print(
        f"Trying to validate input '42': "
        f"{text.validate(42)}"
    )

    print(
        "Processing data: "
        "['Hello', 'Nexus', 'World']"
    )

    text.ingest(["Hello", "Nexus", "World"])

    print("Extracting 1 value...")

    rank, value = text.output()
    print(f"Text value {rank}: {value}")

    print("\nTesting Log Processor...")
    print(
        f"Trying to validate input 'Hello': "
        f"{log.validate('Hello')}"
    )

    logs = [
        {
            "log_level": "NOTICE",
            "log_message": "Connection to server"
        },
        {
            "log_level": "ERROR",
            "log_message": "Unauthorized access!!"
        }
    ]

    print(f"Processing data: {logs}")

    log.ingest(logs)

    print("Extracting 2 values...")

    for _ in range(2):
        rank, value = log.output()
        print(f"Log entry {rank}: {value}")


if __name__ == "__main__":
    main()
