import sys
from typing import IO


def read_file(filename: str) -> str | None:
    try:
        print("=== Cyber Archives Recovery & Preservation ===")
        print(f"Accessing file '{filename}'")

        f: IO[str] = open(filename, "r")
        try:
            content = f.read()

            print("---")
            print(content, end="")
            print("---")

        finally:
            f.close()
            print(f"File '{filename}' closed.")

        return content

    except Exception as e:
        sys.stderr.write(
            f"[STDERR] Error opening file '{filename}': {e}\n"
        )
        return None


def transform_content(content: str) -> str:
    lines = content.splitlines()
    return "\n".join(line + "#" for line in lines) + "\n"


def save_file(filename: str, content: str) -> None:
    try:
        print(f"Saving data to '{filename}'")

        f: IO[str] = open(filename, "w")
        try:
            f.write(content)
        finally:
            f.close()

        print(f"Data saved in file '{filename}'.")

    except Exception as e:
        sys.stderr.write(
            f"[STDERR] Error opening file '{filename}': {e}\n"
        )
        print("Data not saved.")


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: ft_stream_management.py <file>")
        return

    filename = sys.argv[1]
    content = read_file(filename)

    if content is None:
        return

    print("Transform data:")
    print("---")

    new_content = transform_content(content)
    print(new_content, end="")

    print("---")

    sys.stdout.write("Enter new file name (or empty): ")
    sys.stdout.flush()
    new_file = sys.stdin.readline().strip()

    if new_file == "":
        print("Not saving data.")
    else:
        save_file(new_file, new_content)


if __name__ == "__main__":
    main()
