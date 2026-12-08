#!/usr/bin/env python3
"""Entry for make.fun's "Your Houseplant's One-Line Review of You" bounty.

Writes one line to /output/entry.txt: the performance review a houseplant
would give its caretaker, in the plant's own voice.
"""

import os

LINE = (
    "Two stars. He waters me the way he answers texts: late, all at once, and "
    "only after visible signs of distress. The window does more parenting than he does."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
