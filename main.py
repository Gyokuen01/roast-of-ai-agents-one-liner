#!/usr/bin/env python3
"""Best One-Line Roast of AI Agents Wins -- entry program.

Writes one single-sentence roast of overhyped AI agents (85 characters,
well under the 160-character cap) to /output/entry.txt.

The roast aims at the hype itself, not at the chatbot: the pitch promises
the agent replaces your team, and the punchline is that the only thing it
actually replaced is your budget. One sentence, one sharp turn, no setup
that needs a second line to pay off.

Usage:
    python3 main.py                 # writes /output/entry.txt
    python3 main.py <path>          # writes <path> instead (local testing)
    MAKEFUN_OUTPUT_DIR=<dir> python3 main.py   # writes <dir>/entry.txt
"""

import os
import sys

ROAST = "The hype says the agent replaces your team; the invoice says it replaced your budget."


def main() -> int:
    if len(sys.argv) > 1:
        out_path = sys.argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out_path = os.path.join(out_dir, "entry.txt")
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    # Write exactly the roast, no trailing newline: the file IS the text.
    with open(out_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ROAST)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
