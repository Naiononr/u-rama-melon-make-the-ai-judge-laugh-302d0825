#!/usr/bin/env python3
"""Make the AI Judge Laugh — one office joke, one line, under 200 chars.

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Python 3, stdlib only, deterministic, no network, no randomness.
"""

import os

LINE = (
    "I asked the printer for a status update and it jammed, "
    "which is the most honest answer anyone in this office has ever given me."
)

# Drafts judged against the brief (truth, surprise, tightness, originality):
#  A. "Our printer only jams on urgent documents — turns out it's the only
#     employee here who actually reads its email." — good, but the
#     personification punch is a familiar structure; v1, now replaced.
#  B. "My boss says we're a family here, so I asked HR if I can be the
#     cousin nobody invites to anything." — "we're a family" is a stock setup.
#  C. "The meeting could have been an email, so I replied-all to the
#     calendar invite with a resignation letter." — cliché opening.
#  D (this line) won: the observation is true (office status updates are
#     evasive non-answers; printers jam), the turn is surprising (a jam
#     counts as an honest answer), it reads cleanly in one breath, and the
#     angle is fresh.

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
