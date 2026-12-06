"""Last Slice, One Line.

Writes the entry to /output/entry.txt (created if needed).
The line must be exactly one line, 1-140 UTF-8 characters.
"""

import os
import sys

LINE = (
    "I am the last slice, and I have learned the truth: 'You take it, no, "
    "YOU take it' is just eight people agreeing I die alone in this box."
)

MAX_CHARS = 140


def self_check() -> None:
    text = LINE
    if not (1 <= len(text) <= MAX_CHARS):
        raise SystemExit(
            "entry length %d outside 1..%d" % (len(text), MAX_CHARS)
        )
    if text != text.strip():
        raise SystemExit("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if "  " in text:
        raise SystemExit("entry contains consecutive spaces")
    text.encode("utf-8")  # raises if not valid UTF-8-encodable


def main() -> None:
    self_check()
    out_path = os.environ.get("ENTRY_OUTPUT") or "/output/entry.txt"
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
