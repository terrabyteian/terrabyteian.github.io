"""Replay docs/assets/wut/demo.json in a terminal, for demo-gif.tape to record."""

import json
import sys
import time
from pathlib import Path

demo = json.loads((Path(__file__).resolve().parents[2] / "docs/assets/wut/demo.json").read_text())


def sgr(style):
    fg, bg, bold = style
    codes = ["0"] + ["1"] * bold
    for kind, colour in (("38", fg), ("48", bg)):
        if colour:
            codes += [kind, "2", *(str(int(colour[i:i + 2], 16)) for i in (0, 2, 4))]
    return f"\x1b[{';'.join(codes)}m"


sys.stdout.write("\x1b[?25l\x1b[2J")
start = time.monotonic()
for at, rows in demo["frames"]:
    time.sleep(max(0, start + at - time.monotonic()))
    out = "\x1b[?2026h"
    for y, runs in rows:
        out += f"\x1b[{y + 1};1H" + "".join(sgr(demo["styles"][s]) + text for text, s in runs) + "\x1b[0m\x1b[K"
    sys.stdout.write(out + "\x1b[?2026l")
    sys.stdout.flush()
time.sleep(max(0, start + demo["duration"] - time.monotonic()) + 5)
