#!/usr/bin/env python3
"""Write the one-sentence office joke to the output path."""
import os
from pathlib import Path

LINE = (
    "The office printer only jams on urgent documents, which is why "
    "IT calls it the most honest employee in the building."
)


def main() -> None:
    text = LINE + "\n"
    assert 1 <= len(LINE) <= 199, "the joke must fit in one short sentence"
    assert LINE.count(".") == 1, "the joke must be exactly one sentence"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
