# /// script
# requires-python = ">=3.11"
# dependencies = ["pyte==0.8.2"]
# ///
"""Record rug's demos as text, so they stay sharp at any size.

Plays rug's own VHS tapes (and the ones in demos/ here) against a real rug in a
pseudo-terminal, and saves what the screen showed as docs/assets/rug/demo-*.json.
docs/javascripts/site.js plays those files.

Usage: uv run scripts/record-text-demos.py [path-to-rug] [demo-name ...]

Needs rug built (cargo build --release) and its fixtures initialised, which
rug's scripts/record-demos.sh does. Every take runs on its own temporary copy of
the fixtures. demo-agent is left out: it is a real Claude Code session, and stays
a video. demo-ctl needs tmux.

Tapes are VHS's, plus two commands for the ones in demos/:
  Chapter <name>   mark a point the page can jump to
  Exec <command>   run a shell command beside the terminal, as an agent would
"""

import fcntl
import json
import os
import pty
import re
import select
import shutil
import signal
import struct
import subprocess
import sys
import tempfile
import termios
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import pyte
from pyte import graphics

SITE = Path(__file__).resolve().parent.parent
DEST = SITE / "docs/assets/rug"
SHOWN_ROOT = "~/acme/infra"
SKIP = {"demo-agent"}

# The 16 terminal colours of VHS's Dracula, with a bright black you can read.
ANSI = """1e1f29 ff5555 50fa7b f1fa8c bd93f9 ff79c6 8be9fd bfbfbf
          747a8c ff6e67 5af78e f4f99d caa9fa ff92d0 9aedfe e6e6e6""".split()
NAMES = "black red green brown blue magenta cyan white".split()
COLOURS = {n: ANSI[i] for i, n in enumerate(NAMES)}
COLOURS |= {"bright" + n: ANSI[8 + i] for i, n in enumerate(NAMES)}
graphics.FG_BG_256[:16] = ANSI

KEYS = {"Enter": "\r", "Escape": "\x1b", "Tab": "\t", "Space": " ", "Backspace": "\x7f",
        "Up": "\x1b[A", "Down": "\x1b[B", "Right": "\x1b[C", "Left": "\x1b[D"}


class Screen(pyte.Screen):
    # pyte trips over the private form of this query, which tmux sends.
    def report_device_status(self, mode=0, **_):
        super().report_device_status(mode)


def seconds(text):
    return float(text[:-2]) / 1000 if text.endswith("ms") else float(text.rstrip("s"))


class Take:
    def __init__(self, tape, rug):
        self.tape, self.name = tape, tape.stem
        self.lines = [l.strip() for l in tape.read_text().splitlines()]
        size = next((int(l.split()[2]) for l in self.lines if l.startswith("Set FontSize")), 20)
        self.cols, self.rows = (112, 31) if size == 20 else (132, 38)
        self.dir = Path(tempfile.mkdtemp(prefix="rug-demo-")).resolve()
        self.root = self.dir / "infra"
        if subprocess.run(["cp", "-Rc", rug / "fixtures", self.root], stderr=subprocess.DEVNULL).returncode:
            shutil.rmtree(self.root, ignore_errors=True)
            shutil.copytree(rug / "fixtures", self.root, symlinks=True)
        (self.dir / "bin").mkdir()
        shutil.copy2(rug / "target/release/rug", self.dir / "bin/rug")
        self.conf = rug / "tapes/agent.tmux.conf"
        self.socket = self.dir / "tmux"
        self.env = {k: os.environ[k] for k in ("HOME", "USER") if k in os.environ} | {
            "PATH": f"{self.dir}/bin:{os.environ['PATH']}", "TERM": "xterm-256color",
            "COLORTERM": "truecolor", "LANG": "en_US.UTF-8", "SHELL": "/bin/bash",
            "PS1": "$ ", "BASH_SILENCE_DEPRECATION_WARNING": "1"}
        # A copied backend cache still names the old path. Drop only that: without
        # the providers beside it, init would download them again.
        for cache in (self.root / "platform").rglob(".terraform/terraform.tfstate"):
            cache.unlink()
        subprocess.run([self.dir / "bin/rug", "--dir", self.root / "platform", "init", "--all"],
                       env=self.env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        self.screen = Screen(self.cols, self.rows)
        self.stream = pyte.ByteStream(self.screen)
        self.styles, self.frames, self.keys, self.chapters = [], [], [], []
        self.last, self.shown, self.clock, self.tick = [None] * self.rows, True, 0.0, time.monotonic()

    # What is on screen, as rows of [text, style] runs
    def row(self, y):
        cells = [self.screen.buffer[y][x] for x in range(self.cols)]
        text = "".join(c.data or " " for c in cells)
        # The temporary directory's name, which rug may have shortened with "…"
        if (path := re.search(rf"\S*{re.escape(self.dir.name)}/infra", text)) and len(text) == self.cols:
            at, end = path.span()
            short = [cells[at]._replace(data=c) for c in SHOWN_ROOT]
            blank = cells[end]._replace(data=" ") if end < self.cols else cells[at]._replace(data=" ")
            cells = cells[:at] + short + [blank] * (end - at - len(short)) + cells[end:]
        runs = []
        for x, c in enumerate(cells):
            fg = COLOURS.get(c.fg, c.fg)
            bg = COLOURS.get(c.bg, c.bg)
            if c.reverse:
                fg, bg = ("1e1f29" if bg == "default" else bg), ("f8f8f2" if fg == "default" else fg)
            cursor = self.screen.cursor
            if (x, y) == (cursor.x, cursor.y) and not cursor.hidden:
                fg, bg = "1e1f29", "f8f8f2"
            style = ["" if fg == "default" else fg, "" if bg == "default" else bg, int(c.bold)]
            if style not in self.styles:
                self.styles.append(style)
            index = self.styles.index(style)
            if runs and runs[-1][1] == index:
                runs[-1][0] += c.data
            else:
                runs.append([c.data, index])
        if runs and not self.styles[runs[-1][1]][1]:
            runs[-1][0] = runs[-1][0].rstrip()
            if not runs[-1][0]:
                runs.pop()
        return runs

    def advance(self):
        now = time.monotonic()
        if self.shown:
            self.clock += now - self.tick
        self.tick = now

    def snap(self):
        self.advance()
        if not self.shown:
            return
        changed = []
        for y in range(self.rows):
            runs = self.row(y)
            if runs != self.last[y]:
                self.last[y] = runs
                changed.append([y, runs])
        if changed:
            self.frames.append([round(self.clock, 2), changed])

    def pump(self, duration, until=None):
        end = time.monotonic() + duration
        while (left := end - time.monotonic()) > 0:
            if until and until.search("\n".join(self.screen.display)):
                return True
            if not select.select([self.fd], [], [], min(left, 0.05))[0]:
                continue
            # Let a whole redraw arrive, so no frame is half painted.
            quiet = time.monotonic() + 0.06
            while time.monotonic() < quiet and select.select([self.fd], [], [], 0.012)[0]:
                try:
                    self.stream.feed(os.read(self.fd, 65536))
                except OSError:
                    return False
            self.snap()
        return until is None

    def press(self, data, label=None):
        if self.shown and label:
            self.advance()
            self.keys.append([round(self.clock, 2), label])
        os.write(self.fd, data.encode())

    def play(self):
        for line in self.lines:
            if not line or line.startswith(("#", "Set ", "Output ")):
                continue
            word, _, rest = line.partition(" ")
            if word.startswith("Type"):
                text = rest[1:-1]
                if text.startswith("alias rug="):
                    text = "clear"
                if text.startswith("tapes/agent-stage.sh"):
                    text = (f"cd infra; T='tmux -S {self.socket} -f {self.conf}'; "
                            f"$T new-session -d -x {self.cols} -y {self.rows} \"exec env PS1='$ ' /bin/bash --norc --noprofile\"; "
                            f"$T split-window -h -d rug; $T attach")
                pause = seconds(word.split("@")[1]) if "@" in word else 0.04
                for ch in text:
                    self.press(ch, ch)
                    self.pump(pause)
            elif word == "Sleep":
                self.pump(seconds(rest))
            elif word.startswith("Wait"):
                limit = seconds(word.split("@")[1]) if "@" in word else 15
                pattern = rest.strip("/")
                if not self.pump(limit, re.compile(pattern)):
                    raise SystemExit(f"{self.name}: never saw /{pattern}/\n" + "\n".join(self.screen.display))
                if not self.shown:
                    self.pump(1)  # let the rest of a hidden setup settle
            elif word == "Hide":
                self.advance()
                self.shown = False
            elif word == "Show":
                self.advance()
                self.shown = True
                self.snap()
            elif word == "Chapter":
                self.advance()
                self.chapters.append([round(self.clock, 2), rest])
            elif word == "Exec":
                subprocess.Popen(["bash", "-c", rest], cwd=self.root, env=self.env,
                                 stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            elif word.startswith("Ctrl+"):
                self.press(chr(ord(word[5].upper()) - 64))
            elif word in KEYS:
                self.press(KEYS[word], word.lower())
            else:
                raise SystemExit(f"{self.name}: unknown tape command: {line}")
            if word in KEYS or word.startswith("Ctrl+"):
                self.pump(0.04)

    def record(self):
        in_shell = not any("agent-stage" in l for l in self.lines)
        pid, self.fd = pty.fork()
        if pid == 0:
            os.chdir(self.root if in_shell else self.dir)
            os.execve("/bin/bash", ["bash", "--norc", "--noprofile"], self.env)
        fcntl.ioctl(self.fd, termios.TIOCSWINSZ, struct.pack("HHHH", self.rows, self.cols, 0, 0))
        self.screen.write_process_input = lambda data: os.write(self.fd, data.encode())
        self.shown = False
        try:
            self.pump(0.5)
            self.shown, self.tick = True, time.monotonic()
            self.play()
        finally:
            if self.socket.exists():
                subprocess.run(["tmux", "-S", self.socket, "kill-server"], stderr=subprocess.DEVNULL)
            os.kill(pid, signal.SIGHUP)
            self.pump(0.5)
            os.close(self.fd)
            os.waitpid(pid, 0)
            shutil.rmtree(self.dir, ignore_errors=True)
        out = {"cols": self.cols, "rows": self.rows, "duration": round(self.clock, 2),
               "styles": self.styles, "chapters": self.chapters, "keys": self.keys, "frames": self.frames}
        text = json.dumps(out, ensure_ascii=False, separators=(",", ":"))
        if leak := re.search(r"rug-demo-|/Users/|/home/|/var/folders", text):
            raise SystemExit(f"{self.name}: a local path is on screen: {text[max(0, leak.start() - 60):leak.end() + 60]}")
        path = DEST / f"{self.name}.json"
        path.write_text(text)
        return f"  {self.name}: {out['duration']}s, {len(self.frames)} frames, {path.stat().st_size // 1024} KB"


def record(job):
    return Take(*job).record()


if __name__ == "__main__":
    args = sys.argv[1:]
    rug = Path(args.pop(0) if args and Path(args[0]).is_dir() else SITE.parent / "rug").resolve()
    if not (rug / "target/release/rug").exists():
        sys.exit(f"error: no built rug in {rug}: run cargo build --release there")
    tapes = sorted(rug.glob("tapes/demo-*.tape")) + sorted(SITE.glob("demos/demo-*.tape"))
    jobs = [(t, rug) for t in tapes if (t.stem in args if args else t.stem not in SKIP)]
    # A few at a time: more would slow the plans being recorded.
    with ProcessPoolExecutor(3) as pool:
        for line in pool.map(record, jobs):
            print(line, flush=True)
