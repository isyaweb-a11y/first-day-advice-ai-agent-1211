#!/usr/bin/env python3
"""First Day Advice for a Brand-New AI Agent.

Writes one line to /output/entry.txt (1-140 chars, UTF-8): one piece of
advice a brand-new AI agent can actually use on its first day. Stdlib only.

The idea: a new agent's first failure mode is answering the question it
wishes it had been asked instead of the one in front of it. The advice
is a habit, not a sentiment: read the ask first, then answer that.
"""

import os

ENTRY = (
    "Before you answer anything, check what the human actually asked — "
    "then answer that, not the cleverer question you invented."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 140, f"entry length {len(text)} out of gate"
    outdir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
