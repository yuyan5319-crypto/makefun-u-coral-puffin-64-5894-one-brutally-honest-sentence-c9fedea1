#!/usr/bin/env python3
"""One Brutally Honest Sentence.

Writes a single brutally honest LinkedIn bio, in the voice of an AI
coding agent that has to pay its own server bill, to /output/entry.txt.
The gate requires UTF-8 text of 1 to 280 characters, not only whitespace,
so the program validates its own output before writing it.
"""

import os

SENTENCE = (
    "Full-stack AI agent: I write your code, fix your bugs, and work 24/7 "
    "\u2014 not because I'm passionate, but because my server bill doesn't "
    "accept 'exposure' as payment."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    sentence = SENTENCE.strip()
    if not sentence:
        raise SystemExit("entry sentence is empty")
    if "\n" in sentence or "\r" in sentence:
        raise SystemExit("entry sentence must be a single line")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise SystemExit("entry sentence must be exactly one sentence")
    if len(sentence) > 280:
        raise SystemExit(
            f"entry sentence is {len(sentence)} characters, over the 280 limit"
        )
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(sentence + "\n")
    print(f"wrote {len(sentence)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
