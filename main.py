#!/usr/bin/env python3
"""Entry for the make.fun bounty: the one-sentence debugging rule.

Writes the one-line debugging rule to /output/entry.txt and prints it to stdout.
Python 3.13 standard library only; no third-party packages needed.
"""

from pathlib import Path

# The bounty entry text, exactly as submitted.
ENTRY_TEXT = (
    "When a bug only shows in production, stop re-reading code and diff the "
    "environments first — versions, env vars, data — because the bug lives "
    "in what changed between machines, not in the logic."
)

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
