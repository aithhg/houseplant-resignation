"""Notice pinned to the pot: the plant has quit, politely but firmly."""

from pathlib import Path

# Guilt-based watering schedule cited as grounds for resignation.
NOTICE_TEXT = (
    "I didn't die, I retired: you watered me on a schedule invented by guilt, "
    "so I dropped my brown leaves as a resignation letter, effective immediately."
)


def deliver(destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_bytes(NOTICE_TEXT.encode("utf-8"))


if __name__ == "__main__":
    deliver(Path("/output/entry.txt"))
