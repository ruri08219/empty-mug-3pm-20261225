"""Empty Mug at 3 PM — one text, 160 characters max.

Gate: a stdlib-only program writes a UTF-8 text of 1-160 characters
to /output/entry.txt. The entry is a thirsty, dramatic mug stuck on
a desk at 3 PM, asking for a refill.

Judging is pairwise on: the empty 3 PM refill ask, a joke that lands
with a specific surprising turn, the mug's thirsty voice, punch and
tightness with the last word carrying the laugh, and clean everyday
humor.
"""

import os
import sys

# Why this candidate won over the runner-up (the ring-stain / 9-to-3
# version): the breakup framing gives a specific, surprising turn —
# the owner sipping water "like we never happened" — and the final
# ultimatum lands the laugh on the last word, "free". The runner-up
# explained the mug's day but its ending faded instead of punching,
# so it was dropped. 128 characters: tight, no wasted setup, and the
# 3 PM empty-mug refill ask is explicit in the middle beat.
ENTRY = (
    "Day 214 of holding your coffee. It's 3 PM, I'm empty, and you're "
    "sipping water like we never happened. Refill me or set me free."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160


def validate(text):
    """Return text if it passes the gate, else raise ValueError.

    Tightened: reject empty/whitespace-only text and any stray
    newline, so the output file holds exactly one clean line of
    1-160 UTF-8 characters and nothing else.
    """
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if text != text.strip() or not text.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line without newlines")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be {MIN_CHARS}-{MAX_CHARS} chars, got {len(text)}")
    text.encode("utf-8")  # must be valid UTF-8 text
    return text


def main():
    text = validate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
