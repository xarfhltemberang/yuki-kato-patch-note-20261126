#!/usr/bin/env python3
"""Write the patch-note entry for the 'Fix Human Sleep' make.fun bounty.

The entry is a single line of changelog text announcing that human sleep
has been fixed. It is written to /output/entry.txt with no trailing
newline, per the competition gate (UTF-8 text, 1-160 characters).

Joke design: it reads as a genuine changelog line ("Fixed a bug where
sleep crashed...") and the surprise is the crash report — the brain
replaying an embarrassing moment from 2014 in 4K at 3 a.m., the exact
insomnia experience everyone recognises. No explanation of the joke is
given; the line trusts the reader to get it on a single read.
"""

import os

ENTRY = (
    "Fixed a bug where sleep crashed at 3 a.m. so your brain could "
    "replay an embarrassing moment from 2014 in 4K."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
