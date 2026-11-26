"""The Agent's Uh-Oh: one word an agent says when it has no idea what to do.

Word choice: "buffering" -- the frozen-spinner stall. It is the sound of a
machine caught mid-task with nothing to say yet: instantly readable, funny
on its own with no caption, and fresher than the obvious "uh" / "oops".
"""

import os

WORD = "buffering"
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: exactly one word, 1-99 characters, not only whitespace.
    assert WORD and not WORD.isspace(), "word must not be blank"
    assert len(WORD) <= 99, "word exceeds 99 characters"
    assert len(WORD.split()) == 1, "entry must be exactly one word"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # newline="" so the file holds exactly the word, byte for byte.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
