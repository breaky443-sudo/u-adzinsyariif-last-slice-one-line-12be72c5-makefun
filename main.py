"""Last Slice, One Line.

Writes the entry to /output/entry.txt (created if needed).
The line must be exactly one line, 1-140 UTF-8 characters.
"""

import os

LINE = (
    "I am the last slice, and I have learned the truth: 'You take it, no, "
    "YOU take it' is just eight people agreeing I die alone in this box."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
