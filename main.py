"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest popup line to /output/entry.txt.
Deterministic, standard library only, no network, no files read,
no clock. The line is 191 characters, inside the 1 to 199 limit.
"""

from pathlib import Path

LINE = (
    "Restart required to install updates. "
    "Your unsaved invoice is due in 10 minutes, "
    "your laptop has 4% battery, "
    "and this update only moves an icon 2 pixels left. "
    "[Restart now] [Lose it all later]"
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
