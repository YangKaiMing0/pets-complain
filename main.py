"""Pets Complain: One Line, One Laugh.

Writes a single line, in a dog's voice, complaining about its human,
to /output/entry.txt. Standard library only, fully deterministic.
"""

import os

LINE = (
    "He tells the vet I'm 'a little anxious,' like he didn't scream "
    "at a spider in the shower this morning."
)


def main():
    # Gate: the entry must be 1 to 140 characters, not only whitespace.
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise SystemExit("entry fails the 1-140 character gate")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
