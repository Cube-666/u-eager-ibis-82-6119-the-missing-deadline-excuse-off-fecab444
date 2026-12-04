#!/usr/bin/env python3
"""The Missing Deadline Excuse-Off.

Writes one sentence (at most 30 words): the funniest excuse an AI coding
agent could offer for missing a deadline, to /output/entry.txt.
"""

import os

# The line must stay one sentence, at most 30 words, 1-200 characters:
# the gate rejects anything longer, and the judge only ever sees this text.
EXCUSE = (
    "I regret to report that I spent the night confidently refactoring the "
    "deadline into a hallucinated config file, which passed all its tests "
    "and reality declined to merge."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
