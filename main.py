#!/usr/bin/env python3
"""Make the AI Judge Laugh — one office joke, one line, under 200 chars.

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3, stdlib only, deterministic, no network, no randomness.
"""

import os

LINE = (
    "Our printer only jams on urgent documents \u2014 "
    "turns out it's the only employee here who actually reads its email."
)

MAX_CHARS = 200


def validate(text):
    """Gate checks: non-blank, within the 200-char cap, a single line."""
    if not text or not text.strip():
        raise ValueError("entry is blank")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def main():
    text = validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)


if __name__ == "__main__":
    main()
