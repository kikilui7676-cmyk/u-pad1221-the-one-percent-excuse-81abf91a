"""One-line entry: a phone on 1% battery spends its last charge on this sentence."""

import os
from pathlib import Path

LINE = "I have one percent left. I'm spending it on this sentence."
OUTPUT_NAME = "entry.txt"


def entry_path() -> Path:
    out_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / OUTPUT_NAME


def main() -> None:
    if not LINE.strip():
        raise ValueError("entry line must not be empty")
    entry_path().write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
