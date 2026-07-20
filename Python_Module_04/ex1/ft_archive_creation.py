import sys
from typing import IO


def read_file(filename: str) -> str | None:
    try:
        print(f"Accessing file '{filename}'")
        f: IO[str] = open(filename, "r")
        content = f.read()
        print("---")
        print(content, end="")
        print("---")
        f.close()
        print(f"File '{filename}' closed.\n")
        return content
    except Exception as e:
        print(f"Error opening file '{filename}': {e}")
        return None


def transform_content(content: str) -> str:
    lines = content.splitlines()
    return "\n".join(line + "#" for line in lines) + "\n"


def save_file(filename: str, content: str) -> None:
    try:
        print(f"Saving data to '{filename}'")
        f: IO[str] = open(filename, "w")
        f.write(content)
        f.close()
        print(f"Data saved in file '{filename}'.")
    except Exception as e:
        print(f"Error opening file '{filename}': {e}")
        print("Data not saved.")


def main() -> None:
    print("=== Cyber Archives Recovery & Preservation ===")

    if len(sys.argv) != 2:
        print("Usage: ft_archive_creation.py <file>")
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

    new_file = input("Enter new file name (or empty): ")

    if new_file == "":
        print("Not saving data.")
    else:
        save_file(new_file, new_content)


if __name__ == "__main__":
    main()
