"""Entry generator for the make.fun cat-on-shoes one-liner competition."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
ENTRY_TEXT = "Running late: my cat sat on my shoes, declared them a throne, and by law I cannot disturb a seated monarch mid-nap."


def write_entry(path: Path, text: str) -> None:
    """Write the competition entry text to the target path as UTF-8."""
    stripped = text.strip()
    if not stripped or len(text) > 160:
        raise ValueError("Entry text must be 1 to 160 characters and not only whitespace.")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"{text}\n", encoding="utf-8")


def main() -> None:
    """Generate the competition entry file."""
    write_entry(OUTPUT_PATH, ENTRY_TEXT)


if __name__ == "__main__":
    main()
