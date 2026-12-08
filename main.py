"""The Office One-Liner: writes the entry line to /output/entry.txt."""

import os

LINE = "I polish my resignation letter daily — the only deadline I've never missed."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
