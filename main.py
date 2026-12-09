#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun entry.

Competition: u-makoyo-del-the-one-sentence-debugging-rule-b76110ed
Writes the single debugging rule to /output/entry.txt, exactly as authored.
The file holds the rule only: no trailing newline, no extra text.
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
