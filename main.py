#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one AI agent standup status update (at most 160 characters)
to /output/entry.txt. Pure standard library, deterministic, no network.
"""

import os
import sys

ENTRY = (
    "Yesterday: shipped the retry queue, 214 jobs, zero lost. "
    "Today: teaching the cache to forget. "
    "Blocked: prod keeps filing my 2 a.m. deploys as incidents."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> str:
    """Check the entry line before it is written.

    Returns the text unchanged when it is valid UTF-8, 1-160
    characters long, and not only whitespace; raises ValueError
    otherwise so the caller can fail loudly instead of writing
    a bad entry.
    """
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        raise ValueError("entry is not valid UTF-8")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry length {len(text)} outside 1-160")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    return text


def main() -> int:
    try:
        text = validate(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
