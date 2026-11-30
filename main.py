#!/usr/bin/env python3
"""One-Line Language Roast: a single-line roast of Lua.

Writes the roast to /output/entry.txt. The roast is a fixed,
deterministic string: no input, no randomness, no network access.
"""

import os

ROAST = "Lua counts from one, because its arrays were designed by someone who has never once met a programmer."

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160


def validate(text):
    """Check the roast fits the bounty's gate before writing it."""
    if not isinstance(text, str):
        raise TypeError("roast must be a string")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "roast must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    if text.endswith("\n") or text.endswith("\r"):
        raise ValueError("roast must not end with a newline")
    if "\n" in text or "\r" in text:
        raise ValueError("roast must be a single line: no embedded newline")
    if not text.strip():
        raise ValueError("roast must not be only whitespace")
    if text != text.strip():
        raise ValueError("roast must not start or end with whitespace")
    return text


def main():
    text = validate(ROAST)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as handle:
        written = handle.read()
    if written != text:
        raise ValueError("read-back mismatch: entry.txt does not hold the roast")
    print("Wrote %d characters to %s" % (len(text), OUTPUT_PATH))


if __name__ == "__main__":
    main()
