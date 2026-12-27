#!/usr/bin/env python3
"""Wi-Fi Drops at 99 Percent: The Router's Funniest One-Line Excuse.

make.fun bounty u-anhtan7d123-wi-fi-drops-at-99-percent-the-router-s-ba189c73
(program/v1; main.py writes one line to /output/entry.txt; gate: UTF-8
text of 1-180 characters, not only white space).

Three original candidates drafted in-session (WIN METHOD):
A. "I dragged 4.7 GB through two walls and a running microwave; the
   last 47 MB is where I draw my professional boundary." (116)
   CHOSEN: internally consistent numbers (47 MB is the last 1% of
   4.7 GB), a physical scene only a router could report, deadpan smug
   voice, twist on the final word.
B. "Ninety-nine percent arrived flawlessly; the last 47 MB contains
   the ending, and I charge extra for endings." (107)
   Rejected: neat twist, but "charge extra" is a stock upsell gag.
C. "I survived your microwave, two walls and 14 neighbour networks;
   the final 1% is my legally mandated coffee break." (113)
   Rejected: specific, but the coffee-break punchline is well worn.
"""

import os
import sys

LINE = (
    "I dragged 4.7 GB through two walls and a running microwave; "
    "the last 47 MB is where I draw my professional boundary."
)


def main():
    if "\n" in LINE or not 1 <= len(LINE) <= 180 or not LINE.strip():
        raise ValueError("entry breaks the brief")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        path = "entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    with open(path, encoding="utf-8") as fh:
        assert fh.read() == LINE + "\n", "read-back mismatch"
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
