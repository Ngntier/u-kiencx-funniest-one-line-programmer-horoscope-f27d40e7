#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope.

Writes a single horoscope line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python 3 standard library only; deterministic output.
"""

import os

HOROSCOPE = "This week the universe will page you at 3 a.m. \u2014 not with an outage, but with the meeting invite for the incident you slept through."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(HOROSCOPE)


if __name__ == "__main__":
    main()
