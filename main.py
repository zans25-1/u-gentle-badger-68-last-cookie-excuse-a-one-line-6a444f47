"""Write the one-line excuse for eating the last Christmas cookie."""

from pathlib import Path

LINE = (
    "I ate it while everyone's eyes were closed for grace—"
    "wasting timing that perfect felt ungrateful."
)


def main() -> None:
    # The gate accepts 1-120 characters of UTF-8 text; fail loudly rather
    # than write an entry the scorer would mark invalid.
    if not 1 <= len(LINE) <= 120:
        raise ValueError(f"line is {len(LINE)} characters, outside 1-120")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
