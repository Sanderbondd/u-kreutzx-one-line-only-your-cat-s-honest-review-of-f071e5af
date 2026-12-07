#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes a single-line cat review of its human to /output/entry.txt.

The gate requires UTF-8 text of 1 to 120 characters, not only white space.
The entry is a fictional one-liner written by this program: a cat's honest
review of its human, judged on sounding like a cat sizing up its person,
a twist that lands, one concrete feline detail, tight single-line writing,
and freshness past the usual can-opener / empty-bowl material.

Deterministic, no network, no secrets, no input files.
"""

import os
import sys

# The entry: a star-rating review. The setup praises the warm laptop bed,
# then the em-dash turn docks a star over the locked bathroom door, with
# the punchline that the cat pays rent in hairballs. Concrete details: the
# warm laptop (now a bed) and the closed bathroom door. No can-opener or
# empty-bowl material. The turn is folded into the punchline so nothing
# is wasted: praise, dash, verdict.
ENTRY = (
    "Five stars for the warm laptop bed; minus one \u2014 he locks "
    "the bathroom door like I don't pay rent in hairballs."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 120


def gate_ok(text: str) -> bool:
    """Mirror the sealed gate: 1-120 chars, UTF-8, not only whitespace."""
    if not (1 <= len(text) <= MAX_CHARS):
        return False
    if not text.strip():
        return False
    text.encode("utf-8")  # raises if not encodable
    return True


def main() -> int:
    if "\n" in ENTRY:
        print("error: entry must be a single line", file=sys.stderr)
        return 1
    if not gate_ok(ENTRY):
        print(
            f"error: entry fails gate ({len(ENTRY)} chars)",
            file=sys.stderr,
        )
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    # Post-write read-back verification: confirm what actually landed on
    # disk is exactly the entry and still passes the gate, rather than
    # trusting the in-memory check alone.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        print("error: read-back mismatch with ENTRY", file=sys.stderr)
        return 1
    if not gate_ok(written):
        print(
            f"error: written entry fails gate ({len(written)} chars)",
            file=sys.stderr,
        )
        return 1

    print(f"wrote {OUTPUT_PATH} ({len(ENTRY)} chars, read-back verified)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
