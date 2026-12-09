#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off - make.fun bounty entry.

The program writes one original office-life joke, exactly one
sentence, to /output/entry.txt. The joke is a constant in this file:
no input is read, no network is used, and every run writes the
same text, byte for byte.

The joke: sprint planning as calendar Tetris. The setup is a
familiar ritual (fifteen adults shuffling calendar blocks); the
turn is the office's favourite escape hatch, "let's take this
offline", landing on the pretence that dodging the decision counts
as making one.
"""
import os

JOKE = (
    "Sprint planning is just fifteen adults playing calendar Tetris "
    "until someone says 'let's take this offline' and we all pretend "
    "that's a plan."
)


def main():
    # Guard the gate before writing: one sentence, under 200 characters.
    assert JOKE.count(".") == 1 and JOKE.endswith("."), "joke must be one sentence"
    assert 1 <= len(JOKE) <= 199, "joke must be 1-199 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(JOKE)


if __name__ == "__main__":
    main()
