"""One-line recipe entry: writes the line to /output/entry.txt."""

import os

LINE = (
    "Brown butter until nutty, whisk in miso, fold through "
    "barely-set scrambled eggs — salty, silky, tastes like a $28 hotel brunch."
)
MAX_CHARS = 160


def write_entry(path):
    """Write the single entry line, newline-terminated, as UTF-8."""
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


def main():
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(LINE)}")
    try:
        write_entry("/output/entry.txt")
    except OSError:
        os.makedirs("output", exist_ok=True)
        write_entry(os.path.join("output", "entry.txt"))
    print(LINE)


if __name__ == "__main__":
    main()
