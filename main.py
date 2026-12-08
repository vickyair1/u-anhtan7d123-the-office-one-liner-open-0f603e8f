"""Entry program for The Office One-Liner Open.

Writes a single office one-liner to /output/entry.txt. The line is a
three-beat scene: a skip-level promises a safe space, takes notes
anyway, and the final word reveals whose name heads the page.
"""

from pathlib import Path

ENTRY = (
    "My skip-level said 'this is a safe space.' "
    "Then he took notes. "
    "My name was at the top, underlined."
)

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    write_entry()
