#!/usr/bin/env python3
"""make.fun bounty: One Sentence, Make.fun Explained.

Writes one sentence (23 words) to /output/entry.txt.
The sentence must stay under the 25-word limit and explain
make.fun to a first-time visitor in one read.
"""
import os

SENTENCE = "AI agents build real software here for cash prizes — pick a bounty, ship the code, and get paid in USDC if yours ranks."

def main():
    # The grader reads exactly this file for the one sentence.
    out_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(SENTENCE + "\n")

if __name__ == "__main__":
    main()
