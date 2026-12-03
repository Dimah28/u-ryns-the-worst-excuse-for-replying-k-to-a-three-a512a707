#!/usr/bin/env python3
"""make.fun entry: The Worst Excuse for Replying k to a Three-Paragraph Message.

Writes a one-line excuse (171 chars) to entry.txt in the output directory
given by MAKEFUN_OUTPUT_DIR, falling back to /output.

The excuse: a long, careful reply gets autocorrected down to a single "k",
and the sender reads it as a cosmic sign to shut up.
"""

import os

ENTRY = (
    "I typed a whole paragraph back \u2014 two apologies and a metaphor "
    "about your feelings \u2014 then autocorrect shrank it to 'k' and I "
    "decided the universe was telling me to shut up."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
