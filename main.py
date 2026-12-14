"""Borrowed My Face.

Writes the single excuse line for the make.fun bounty
"The Funniest One-Line Late Excuse" to /output/entry.txt.
The gate allows one sentence of 1-160 characters; this entry is 112.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my twin borrowed my face to unlock my phone "
    "while I slept and told you 'on my way' an hour ago."
)


def write_entry(path: str = "/output/entry.txt") -> str:
    assert 1 <= len(EXCUSE) <= 160, "entry must be 1-160 characters"
    assert "\n" not in EXCUSE, "entry must be one line"
    assert EXCUSE.endswith("."), "entry must be one complete sentence"
    assert EXCUSE.count(".") == 1, "entry must be a single sentence"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    return EXCUSE


if __name__ == "__main__":
    line = write_entry()
    print(f"{line} ({len(line)}/160 characters)")
