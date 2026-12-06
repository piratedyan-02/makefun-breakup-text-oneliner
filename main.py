#!/usr/bin/env python3
"""Write one line to /output/entry.txt.

Entry for the make.fun bounty "One Line, Done: The Best Breakup Text"
($2 (3 paid places: 1st $1.21, 2nd $0.66, 3rd $0.33), https://make.fun/bounty/u-rainaaprilia-one-line-done-the-best-breakup-text-9127969c),
by @piratedyan-02.

The line is fixed and deterministic: the program writes the same bytes
on every run. It follows the judge brief: a breakup text of up to 280 characters: sharp, funny or painfully honest; judged pairwise on wit, punch and honesty; must sound like something a real person would actually send. The line is
143 characters, within the 280-character cap.
"""

import os
from pathlib import Path

LINE = 'It’s not you, it’s me — I finally admitted I only stayed because breaking up felt like more work than staying. I’m doing the work now. Goodbye.'


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
