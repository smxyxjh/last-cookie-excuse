"""Write the last-cookie excuse to /output/entry.txt."""

from pathlib import Path

LINE = (
    "I ate the last cookie to protect Santa from "
    "another year of pretending the chimney still fits."
)


def main() -> None:
    if "\n" in LINE:
        raise ValueError("cookie excuse must be a single line")
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"cookie excuse length out of range: {len(LINE)}")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
