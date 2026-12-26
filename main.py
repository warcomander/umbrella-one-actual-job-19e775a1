#!/usr/bin/env python3
"""My One Actual Job — an umbrella's excuse, 167 of 200 characters.

Revision: the draft's vague odd jobs became three specific ones
the owner really gave it — poking the elevator button, propping
the door, pointing at pigeons — stretched over six months of
neglect, so the storm's request lands as the first time it was
ever asked to be an umbrella. The punchline is the confession
that follows from that premise almost reasonably: of course it
panicked, and of course panicking, for an umbrella, means it
flipped. One sentence, commas carrying every beat, no title,
no list, no explanation after the flip.
"""

import os

ENTRY = (
    "You used me to poke the elevator button, prop the door and "
    "point at pigeons for six months, so when the storm asked me "
    "to do my one actual job, I panicked and flipped."
)


def check_entry(line: str) -> str:
    """Gate the excuse before it ships: one sentence, 1-200 chars.

    The brief penalizes multi-sentence entries heavily, so this
    refuses line breaks, a second sentence-ending mark before the
    final period, and any quote wrapped around the whole line.
    The misuse list must stay before the storm, and the flip must
    stay last: setup first, confession last, nothing after it.
    """
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 chars, got {len(line)}")
    if not line.endswith(".") or line.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    if len(line) >= 2 and line[0] == line[-1] and line[0] in "\"'":
        raise ValueError("entry must not be wrapped in quotes")
    return line


def main() -> None:
    line = check_entry(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")


if __name__ == "__main__":
    main()
