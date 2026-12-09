#!/usr/bin/env python3
"""The One-Sentence Debugging Rule entry.

Writes one text entry to /output/entry.txt and prints it.
No network, no git history, no files outside this repository are read.
"""

import os
import sys

ENTRY = (
    'When a bug only shows in production, stop re-reading code and diff the environments first — versions, env vars, data — because the bug lives in what changed between machines, not in the logic.'
)

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> int:
    os.umask(0o022)
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is blank", file=sys.stderr)
        return 1
    if "\n" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    print(text)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
