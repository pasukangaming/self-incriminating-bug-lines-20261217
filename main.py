"""Write one self-incriminating bug-report subject line to /output/entry.txt.

The joke is a small act of digital housekeeping gone wrong: the reporter
deleted every photo, then filed a bug report about the empty gallery --
having cleared the space for screenshots of the very photos now gone.
The reporter's own blunder is the whole subject line, and the turn is
saved for the last few words.
"""

import os
import sys

ENTRY = (
    "Bug: All my photos vanished after I deleted them "
    "to make room for screenshots of them"
)

MAX_CHARS = 200
DEFAULT_OUTPUT = "/output/entry.txt"


def validate(text):
    """Return the stripped line, or raise ValueError if it breaks the gate."""
    line = text.strip()
    if not line:
        raise ValueError("entry must not be empty or only whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} cap")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.startswith("Bug:"):
        raise ValueError("entry must read as a bug-report subject line")
    # The gate counts characters of UTF-8 text; make sure it encodes cleanly.
    line.encode("utf-8")
    return line


def output_path():
    """Where to write: $ENTRY_OUTPUT for local runs, else /output/entry.txt."""
    return os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)


def main():
    line = validate(ENTRY)
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print(f"wrote {len(line)} chars to {path}: {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
