"""Emit a one-line excuse for a cat who has claimed a pair of shoes.

The whole entry is the single sentence below.  This little program checks
that it still obeys the contest shape -- exactly one line, no longer than
159 characters, plain ASCII, nothing stray at either end -- and then
drops it into ``entry.txt`` inside the output folder it is handed.
"""

import os
from pathlib import Path

EXCUSE = (
    "Sorry I'm late: my cat is on my warm shoes, unblinking, and moving "
    "her breaks the treaty I promised her last night - I'm missing "
    "standup for diplomacy."
)

LIMIT = 159


def check(sentence: str) -> str:
    """Return the sentence if it fits the rules, otherwise complain."""
    if sentence != sentence.strip():
        raise ValueError("the excuse has padding at one of its ends")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("the excuse must stay on a single line")
    if len(sentence) > LIMIT:
        raise ValueError(
            f"the excuse runs to {len(sentence)} characters, over {LIMIT}"
        )
    try:
        sentence.encode("ascii")
    except UnicodeEncodeError as err:
        raise ValueError("the excuse contains a non-ASCII character") from err
    if not sentence:
        raise ValueError("the excuse is empty")
    return sentence


def destination() -> Path:
    """Where entry.txt belongs: the given output dir, else /output."""
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    line = check(EXCUSE)
    target = destination()
    target.write_text(line + "\n", encoding="ascii")
    print(line)
    print(f"({len(line)} characters, written to {target})")


if __name__ == "__main__":
    main()
