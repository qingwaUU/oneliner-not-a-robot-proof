#!/usr/bin/env python3
"""Funniest "I'm Not a Robot" Proof Wins — make.fun entry.

Writes one sentence to /output/entry.txt: the funniest proof the writer
is a human and not an AI agent passing a test. Stdlib only, deterministic,
no network.
"""

import os

ENTRY = "I've been picking traffic lights for ten minutes and still don't know if the pole counts — that's how you know I'm human."
# Single sentence, 23 words (limit 25), 121 characters (gate: 1-250).


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
