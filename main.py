#!/usr/bin/env python3
"""One Line You Say to Your Alarm Clock entry for make.fun.

Writes the line muttered to a ringing alarm clock to
/output/entry.txt as UTF-8, exactly 43 characters, one line,
no trailing newline, mode 0644. The speaker concedes to the
alarm, then outsources the actual getting up to their legs.
"""

import os

ENTRY = "Okay, okay, I'm awake. Now go tell my legs."


def checked_entry() -> str:
    """Return ENTRY after confirming it fits the 1-160 character gate.

    The gate rejects empty output, output over 160 characters, and
    anything that is not a single line, so validate all three before
    writing instead of discovering a bad entry after submission.
    """
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry length {len(ENTRY)} outside 1-160")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    return ENTRY


def write_entry(path: str = "/output/entry.txt") -> str:
    """Write the checked entry to path with mode 0644 and return path."""
    entry = checked_entry()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(entry)
    os.chmod(path, 0o644)
    return path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
