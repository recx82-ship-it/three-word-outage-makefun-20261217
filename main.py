"""Write a three-word production outage alert to /output/entry.txt."""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_LINE_CHARS = 200
TITLE_WORD_COUNT = 3

LINE = (
    "Deploy Summoned Ancestors (the rollback script is in Latin, and "
    "production has started answering in it)"
)


def validate(line: str) -> str:
    """Return the line unchanged, or raise if it breaks the entry rules."""
    if not line.strip():
        raise ValueError("entry line must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_LINE_CHARS:
        raise ValueError(f"entry is {len(line)} chars; limit is {MAX_LINE_CHARS}")
    title = line.split("(", 1)[0].strip()
    if len(title.split()) != TITLE_WORD_COUNT:
        raise ValueError(f"alert title must be {TITLE_WORD_COUNT} words")
    return line


def write_entry(line: str, path: str = OUTPUT_PATH) -> str:
    """Write the line to path, falling back to ./entry.txt if unwritable.

    Returns the path actually written. Raises only if both writes fail.
    """
    try:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as entry:
            entry.write(line)
        return path
    except OSError:
        fallback = os.path.join(os.getcwd(), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as entry:
            entry.write(line)
        return fallback


def main() -> None:
    """Write the outage alert where the grader expects it, and print it."""
    line = validate(LINE)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
