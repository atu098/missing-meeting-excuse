#!/usr/bin/env python3
"""The Funniest Excuse for Missing a Meeting.

Draft notes (why this line, for this bounty only):
- The brief: one English sentence, at most 20 words, that an
  employee could actually say to their boss after completely
  forgetting an important meeting. Humor first, then freshness,
  then how naturally it comes out of a real person's mouth.
- No traffic, no dog, no dead phone: the judge brief names
  those clichés, so the excuse has to come from inside the
  employee's own head instead of from the outside world.
- The setup is true to life: the reminder did fire. That honesty
  makes it sayable: it confesses before it jokes.
- The quoted thought, "Great, someone responsible is on this,"
  lets the boss hear the exact moment of self-deception, in
  the employee's own cheerful inner voice, not a summary of it.
- "Someone responsible" is the sting in disguise: it quietly
  admits the speaker does not count themselves as that person.
- The punchline turns on identity, not circumstance: the
  responsible someone was me. It lands in the last four words,
  so the sentence is still accelerating when it ends.
- Self-deprecating, not blame-shifting: the only register that
  survives being said out loud to an actual boss.
"""

import os
import sys

# The excuse itself: one sentence, confession first, twist last.
LINE = (
    "Sorry, I got the reminder and thought, 'Great, someone "
    "responsible is on this,' forgetting that someone was me."
)

MAX_CHARS = 150  # the gate: /output/entry.txt is 1 to 150 characters
MAX_WORDS = 20  # the brief: a single sentence of at most 20 words


def check(line: str) -> str:
    """Gate self-check, run before anything is written."""
    if not line.strip():
        raise ValueError("entry is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows 1-{MAX_CHARS}")
    words = line.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words, brief allows {MAX_WORDS}")
    line.encode("utf-8")  # the gate wants UTF-8 text
    return line


def output_path() -> str:
    """$MAKEFUN_OUTPUT_DIR/entry.txt, else /output/entry.txt."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(base, "entry.txt")


def main() -> int:
    line = check(LINE)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    print(f"wrote {len(line)} chars, {len(line.split())} words to {path}")
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
