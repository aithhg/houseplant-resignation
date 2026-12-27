"""Entrypoint: write the one-line entry to /output/entry.txt (1-200 chars, one line)."""
from pathlib import Path

LINE = "I didn't die, I retired: you watered me on a schedule invented by guilt, so I dropped my brown leaves as a resignation letter, effective immediately."
OUTPUT_PATH = Path("/output/entry.txt")

def write_entry() -> Path:
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE, encoding="utf-8")
    return OUTPUT_PATH

def main() -> None:
    write_entry()

if __name__ == "__main__":
    main()
