#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun entry.

Competition: u-makoyo-del-the-one-sentence-debugging-rule-b76110ed
Writes the single debugging rule to /output/entry.txt, exactly as authored.
The file holds the rule only: no trailing newline, no extra text.

Docstring clarified 2026-12-09 to state the trap and the move explicitly:
the trap is blaming the code instead of questioning one's own assumption;
the move is to start the search at that unchecked assumption. The rule
text and the output logic are unchanged by this clarification.
"""

from pathlib import Path

RULE = "Assume the code is correct and you are wrong; you will find the bug exactly as fast as your ego allows."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(RULE, encoding="utf-8")
    print(f"wrote {len(RULE)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
