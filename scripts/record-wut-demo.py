# /// script
# requires-python = ">=3.11"
# dependencies = ["pyte==0.8.2"]
# ///
"""Record wut's demo as text, in the format docs/javascripts/site.js plays.

wut shows every program on the machine, so it is never recorded on a real one:
it runs in a container with a small workload of its own (demos/wut/stage.sh).

Usage: uv run scripts/record-wut-demo.py [path-to-wut]

Needs Docker, cargo-zigbuild, and a wut checkout whose dependencies are in the
local cargo registry (any earlier build does that).
"""

import fcntl
import importlib.util
import json
import os
import platform
import pty
import re
import struct
import subprocess
import sys
import termios
import time
from pathlib import Path

SITE = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("rug_demos", SITE / "scripts/record-text-demos.py")
base = importlib.util.module_from_spec(spec)
spec.loader.exec_module(base)
NAME = "wut-demo"
DIM = "747a8c"


class Screen(base.Screen):
    # pyte knows no dim text. wut has no italics, so those stand in for it.
    def select_graphic_rendition(self, *codes, **options):
        swap = {2: (3,), 22: (22, 23)}
        # Leave 38;5;2 and the like alone: there the 2 is part of a colour.
        if 38 not in codes and 48 not in codes:
            codes = [new for code in codes for new in swap.get(code, (code,))]
        super().select_graphic_rendition(*codes, **options)


class Take(base.Take):
    def __init__(self, wut, target):
        self.cols, self.rows = 132, 34
        self.dir = Path("/nonexistent/wut-demo")  # only used to hide rug's temporary paths
        self.screen = Screen(self.cols, self.rows)
        self.stream = base.pyte.ByteStream(self.screen)
        self.styles, self.frames, self.keys, self.chapters = [], [], [], []
        self.last, self.shown, self.clock, self.tick = [None] * self.rows, False, 0.0, time.monotonic()
        cargo = Path(os.environ.get("CARGO_HOME", Path.home() / ".cargo")) / "registry"
        subprocess.run(["docker", "run", "-d", "--rm", "--init", "--name", NAME, "--cpus", "10",
                        "-v", f"{wut}:/src:ro", "-v", f"{cargo}:/usr/local/cargo/registry",
                        "-v", f"{wut}/target/{target}/release/wut:/usr/local/bin/wut:ro",
                        NAME, "sleep", "600"], check=True, stdout=subprocess.DEVNULL)

    def row(self, y):
        line = self.screen.buffer[y]
        dimmed = {x: c for x, c in line.items() if c.italics and c.fg == "default"}
        line.update({x: c._replace(fg=DIM) for x, c in dimmed.items()})
        runs = super().row(y)
        line.update(dimmed)
        return runs

    def stage(self, step):
        subprocess.run(["docker", "exec", "-d", NAME, "/srv/api/stage.sh", step], check=True)

    def see(self, pattern, limit=15):
        if not self.pump(limit, re.compile(pattern)):
            raise SystemExit(f"never saw /{pattern}/\n" + "\n".join(self.screen.display))

    def chapter(self, name):
        self.advance()
        self.chapters.append([round(self.clock, 2), name])

    def key(self, name, data=None, pause=0.5):
        self.press(data or base.KEYS.get(name, name), name.lower())
        self.pump(pause)

    def play(self):
        self.stage("services")
        self.see(r"node server\.js")
        self.pump(5)
        self.advance()
        self.shown = True
        self.snap()
        self.chapter("calm")
        self.pump(3.5)
        self.chapter("busy")
        self.stage("build")
        self.see("mostly rustc|because of rustc|rustc ×")
        self.pump(4)
        self.stage("encode")
        self.see("ffmpeg")
        self.pump(4)
        self.chapter("inside")
        self.key("/", pause=0.4)
        for c in "nginx":
            self.key(c, pause=0.12)
        self.key("Enter", pause=0.8)
        self.key("Down", pause=0.8)
        self.key("Enter", pause=3)
        self.key("Enter", pause=0.6)
        self.key("esc", "\x1b", pause=0.5)
        self.key("esc", "\x1b", pause=1.2)
        self.chapter("stop")
        self.key("/", pause=0.4)
        for c in "ffmpeg":
            self.key(c, pause=0.12)
        self.key("Enter", pause=0.6)
        self.key("Down", pause=0.9)
        self.key("x", pause=2.2)
        if "Stop ffmpeg" not in "\n".join(self.screen.display):
            raise SystemExit("no question about ffmpeg\n" + "\n".join(self.screen.display))
        self.key("y", pause=1.2)
        self.key("esc", "\x1b", pause=0.4)
        self.key("esc", "\x1b", pause=4)
        self.advance()

    def record(self):
        pid, self.fd = pty.fork()
        if pid == 0:
            time.sleep(0.3)  # until the terminal has its size
            os.execvp("docker", ["docker", "exec", "-it", "-e", "TERM=xterm-256color", "-e", "COLORTERM=truecolor",
                                 "-e", "LANG=C.UTF-8", NAME, "wut"])
        fcntl.ioctl(self.fd, termios.TIOCSWINSZ, struct.pack("HHHH", self.rows, self.cols, 0, 0))
        self.screen.write_process_input = lambda data: os.write(self.fd, data.encode())
        try:
            self.play()
        finally:
            subprocess.run(["docker", "rm", "-f", NAME], stdout=subprocess.DEVNULL)
        out = {"cols": self.cols, "rows": self.rows, "duration": round(self.clock, 2), "styles": self.styles,
               "chapters": self.chapters, "keys": self.keys, "frames": self.frames}
        text = json.dumps(out, ensure_ascii=False, separators=(",", ":"))
        if leak := re.search(r"/Users/|/home/|/var/folders", text):
            raise SystemExit(f"a local path is on screen: {text[max(0, leak.start() - 60):leak.end() + 60]}")
        path = SITE / "docs/assets/wut/demo.json"
        path.write_text(text)
        print(f"{path.relative_to(SITE)}: {out['duration']}s, {len(self.frames)} frames, {path.stat().st_size // 1024} KB")


if __name__ == "__main__":
    wut = Path(sys.argv[1] if len(sys.argv) > 1 else SITE.parent / "wut").resolve()
    target = f"{'aarch64' if platform.machine() in ('arm64', 'aarch64') else 'x86_64'}-unknown-linux-gnu"
    subprocess.run(["cargo", "zigbuild", "--release", "--target", target], cwd=wut, check=True)
    subprocess.run(["docker", "build", "-q", "-t", NAME, SITE / "demos/wut"], check=True)
    Take(wut, target).record()
