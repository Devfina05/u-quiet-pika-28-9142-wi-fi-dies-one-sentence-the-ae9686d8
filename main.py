"""Write one funny sentence: the backup plan for dead Wi-Fi.

The sentence is assembled from four short parts so the whole entry
stays a single sentence within the 240-character gate, then written
as UTF-8 text to /output/entry.txt. No dependencies, no network,
and the same output on every run.
"""

from pathlib import Path

OPENING = "When the Wi-Fi dies, I give the router its"
RITUAL = "sacred ten-second unplug,"
TWIST = "and if the red light survives, I move to the café"
PUNCHLINE = "and pay rent in muffins."


def build_entry() -> str:
    """Join the four parts into the single judged sentence."""
    parts = [OPENING, RITUAL, TWIST, PUNCHLINE]
    return " ".join(parts)


def main() -> None:
    entry = build_entry()
    assert "\n" not in entry
    assert 1 <= len(entry) <= 240
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
