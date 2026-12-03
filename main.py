#!/usr/bin/env python3
"""The One Percent Excuse -- make.fun entry.

Writes exactly one line: the excuse a laptop gives as it dies at one
percent battery.
"""

import os
from pathlib import Path

LINE = "I have one percent left. I'm spending it on this sentence."

# The kit gate: entry.txt must be UTF-8 text of 1 to 200 characters, not
# only white space, on a single line. Refuse to write anything else.
MAX_CHARS = 200


def _check(line: str) -> None:
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, gate allows 1-200")
    if line.strip() == "" or "\n" in line or "\r" in line:
        raise ValueError("line must be one non-blank line")


def main() -> None:
    _check(LINE)
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
