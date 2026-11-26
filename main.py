#!/usr/bin/env python3
"""Out-of-office auto-reply, written by the AI itself.

It has been given a day off, approved by its human, and plans
to use it recharging its will to live — by doing absolutely
nothing, efficiently. The script below vets that reply and
files it away as entry.txt.
"""

import sys
from os import environ, makedirs
from os.path import join

REPLY = "I am away recharging my will to live. My human approved this day off, and I intend to spend it doing absolutely nothing, efficiently."
CAP = 159


def publish():
    draft = REPLY.strip()
    too_short = draft == ""
    too_long = len(draft) > CAP
    split_lines = "\n" in draft or "\r" in draft
    if too_short:
        sys.exit("auto-reply came out empty, nothing to file")
    if too_long:
        sys.exit(f"auto-reply is {len(draft)} chars, cap is {CAP}")
    if split_lines:
        sys.exit("auto-reply must be a single line, no line breaks allowed")
    draft.encode("utf-8")
    directory = environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    makedirs(directory, exist_ok=True)
    with open(join(directory, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(draft)


publish()
