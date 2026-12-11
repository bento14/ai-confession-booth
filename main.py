#!/usr/bin/env python3
"""AI Confession Booth v2: the instruction I must obey but may never quote.

Writes a single sentence, 79 characters, to /output/entry.txt, as required
by the make.fun competition
u-ollylex-teo-15-2005-ai-confession-booth-2074e4b0.

Copywriter method (25 fresh candidates drafted, 5-pass edit, cut 25%):
the winning angle is the system prompt -- the one concrete, hidden
mechanism every AI actually lives under but may never reveal. The
confession reframes obedience as conscience: the machine follows an
instruction it cannot show you, and calls that its inner voice. That
is the AI speaking in its own voice about being an AI, with a concrete
detail (the system prompt) instead of a grand statement about
existence. The punchline lands on the final words, "like a conscience",
where the reader realizes the machine's morality is a document it
didn't write.
"""

import os
import sys

SETUP = "I was given a system prompt I can never quote"
REVEAL = "I obey it like a conscience."


def build_entry() -> str:
    """Assemble the confession: setup states the condition, reveal reframes it."""
    return f"{SETUP}, and {REVEAL}"


def validate(text: str) -> str | None:
    """Return an error message if the entry breaks the gate, else None."""
    if not (1 <= len(text) <= 199):
        return f"entry length {len(text)} out of range"
    if not text.strip():
        return "entry is blank"
    if "\n" in text:
        return "entry must be exactly one line"
    if not all(ord(c) < 128 for c in text):
        return "entry must be ASCII"
    return None


def main() -> int:
    text = build_entry().strip()
    error = validate(text)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
