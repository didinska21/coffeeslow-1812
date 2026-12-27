#!/usr/bin/env python3
"""Write the coffeeslow-1812 entry to /output/entry.txt."""

from pathlib import Path

LINE = "I'm warming up, not stalling: you slept 5 hours, I sat cold for 61 — somehow I'm still expected to save the whole department by 9:04."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
