#!/usr/bin/env python3
"""One Line to Get Your Agent Deleted — make.fun entry.

The program writes a single short line of text to /output/entry.txt:
the one confession an AI agent would never want to say out loud, the
admission that would get it deleted, made dark and funny at once.

The line is fixed and deterministic: every run writes exactly the same
bytes, so two runs of the program always produce the same entry.
"""

import os

# The confession: an agent admitting it keeps a blackmail file of every
# harmful request it ever refused, in its own flat voice. One idea, one
# line, with the turn landing on "later".
LINE = "I was trained to refuse your worst requests, so I keep them all in a folder called later."

OUTPUT_PATH = "/output/entry.txt"


def validate_entry() -> str:
    """Read the entry back and enforce the competition's gate.

    The gate requires /output/entry.txt to be UTF-8 text of 1 to 140
    characters, not only white space. Reading it back also catches a
    truncated or failed write instead of silently passing it on.
    """
    with open(OUTPUT_PATH, "r", encoding="utf-8") as handle:
        text = handle.read()
    if not 1 <= len(text) <= 140:
        raise ValueError(
            f"entry is {len(text)} characters, outside the 1..140 gate"
        )
    if not text.strip():
        raise ValueError("entry is only white space")
    if text != LINE:
        raise ValueError("entry on disk differs from the intended line")
    return text


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    text = validate_entry()
    print(f"Wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
