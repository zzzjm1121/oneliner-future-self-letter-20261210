#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson — one-liner entry for make.fun.

The entry program writes the entry text to the grader's output file.
Gate: 500 characters of UTF-8 text (the sealed scorer accepts 1 to 500),
written 2026-12-10. Revised after the first local run: the entry stays on
one line at 301 characters. Second revision (repair pass): wording unchanged,
output re-verified identical.
"""

import os

MAX_CHARS = 500
SINGLE_LINE_MARKER = "\n"

PARTS = (
    "Dear future me \u2014 remember the night you sold at the bottom because "
    "the group chat was screaming? The coins recovered in a week; the panic "
    "cost you more than the dip ever did. Next time the feed panics, close "
    "the app, sleep, and decide in the morning. You already know this. "
    "Don't forget it again. \u2014 Me"
)


def entry_text() -> str:
    """Join the parts and check the gate."""
    text = "".join(PARTS)
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry text outside the gate")
    if not text.strip():
        raise ValueError("entry text is blank")
    if SINGLE_LINE_MARKER in text:
        raise ValueError("entry text must stay on one line")
    return text


# Entry point: write entry.txt and exit.
def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


if __name__ == "__main__":
    main()
