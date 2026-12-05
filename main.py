#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Prints the entry line to stdout and writes the exact same text to
entry.txt in the output directory (MAKEFUN_OUTPUT_DIR, default /output).

Entry for https://make.fun/bounty/u-witty-gecko-78-the-end-is-nigh-funniest-doomsday-c27a533b
"""

import os
from pathlib import Path

# No character cap is published in the competition's requirements API,
# so the entry caps itself at 140 characters (excluding the newline).
MAX_LENGTH = 140

LINE = "February 29, 2032: the calendar runs out of leap days, so time shrugs, clocks out, and never clocks back in."

assert "\n" not in LINE, "entry must be a single line"
assert len(LINE) <= MAX_LENGTH, f"entry is {len(LINE)} chars, over the {MAX_LENGTH} cap"


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    text = LINE + "\n"
    (output_dir / "entry.txt").write_text(text, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
