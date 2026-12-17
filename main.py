"""Last cookie confession entry."""

import os

LINE = "I ate the last cookie to protect Santa from another year of pretending the chimney still fits."


def validate(text: str) -> None:
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not text.strip() or len(text) > 120:
        raise ValueError("entry must be non-empty and at most 120 characters")


def main() -> None:
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
