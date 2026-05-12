#!/usr/bin/env python3
"""
Claude Code Status Line  -  Windows Renderer
============================================
Reads JSON from stdin (Claude Code's session payload) and writes a single
colourised ANSI line to stdout: folder, git branch, model, context %,
5-hour usage %, 7-day usage %, and 5-hour reset time.

This file is invoked by Claude Code on every conversation tick.
Do not run it directly — it's called via the "statusLine" entry in
~/.claude/settings.json:

    "statusLine": {
        "type":    "command",
        "command": "\"C:/Python312/python.exe\" \"C:/Users/<you>/.claude/statusline.py\"",
        "padding": 0
    }

Repo: https://github.com/ajvizganapathy-pixel/claude-statusline-windows
License: MIT
"""
from __future__ import annotations

import datetime
import json
import os
import pathlib
import subprocess
import sys

# ── Enable ANSI colour in legacy Windows consoles ─────────────────────────────
if sys.platform == "win32":
    try:
        import ctypes
        k = ctypes.windll.kernel32
        h = k.GetStdHandle(-11)
        mode = ctypes.c_ulong()
        if k.GetConsoleMode(h, ctypes.byref(mode)):
            k.SetConsoleMode(h, mode.value | 0x0004)  # ENABLE_VIRTUAL_TERMINAL_PROCESSING
    except Exception:
        pass

# ── ANSI palette ──────────────────────────────────────────────────────────────
def _c(code: str, text: str) -> str:
    return f"\033[{code}m{text}\033[0m"

BLUE    = lambda t: _c("38;5;39",  t)   # folder
MAGENTA = lambda t: _c("38;5;213", t)   # git branch
CYAN    = lambda t: _c("38;5;87",  t)   # model / 7-day
YELLOW  = lambda t: _c("38;5;220", t)   # context
GREEN   = lambda t: _c("38;5;77",  t)   # 5-hour
RED     = lambda t: _c("38;5;203", t)   # reset time

# ── Nerd Font icons (boxes if Nerd Font not installed) ────────────────────────
IC_FOLDER = "\uf07b"   # nf-fa-folder
IC_BRANCH = "\ue0a0"   # nf-pl-branch
IC_ROBOT  = "\uea77"   # nf-md-robot
IC_BOLT   = "\uf0e7"   # nf-fa-bolt
IC_CLOCK  = "\uf017"   # nf-fa-clock
IC_CAL    = "\uf073"   # nf-fa-calendar
IC_RESET  = "\uf021"   # nf-fa-refresh

# ── Helpers ───────────────────────────────────────────────────────────────────
def read_stdin() -> dict:
    try:
        raw = sys.stdin.buffer.read()
        return json.loads(raw) if raw.strip() else {}
    except Exception:
        return {}

def git_branch(cwd: str) -> str:
    """Return current branch or short SHA; silent on failure."""
    flags = 0x08000000 if sys.platform == "win32" else 0   # CREATE_NO_WINDOW
    try:
        r = subprocess.run(
            ["git", "-C", cwd, "symbolic-ref", "--short", "HEAD"],
            capture_output=True, text=True, timeout=2, creationflags=flags,
        )
        b = r.stdout.strip()
        if b:
            return b
        r = subprocess.run(
            ["git", "-C", cwd, "rev-parse", "--short", "HEAD"],
            capture_output=True, text=True, timeout=2, creationflags=flags,
        )
        return r.stdout.strip()
    except Exception:
        return ""

def fmt_reset(ts) -> str:
    """Accept an epoch int/float OR an ISO-8601 string; return e.g. '7:40 PM'."""
    if not ts:
        return ""
    try:
        if isinstance(ts, (int, float)):
            epoch = int(ts)
        else:
            iso = str(ts).replace("Z", "+00:00")
            epoch = int(datetime.datetime.fromisoformat(iso).timestamp())
        return datetime.datetime.fromtimestamp(epoch).strftime("%I:%M %p").lstrip("0")
    except Exception:
        return ""

# ── Main ──────────────────────────────────────────────────────────────────────
def main() -> None:
    data = read_stdin()

    cwd       = (data.get("cwd")
                 or (data.get("workspace") or {}).get("current_dir")
                 or os.getcwd())
    model     = (data.get("model") or {}).get("display_name", "Claude")
    ctx_pct   = (data.get("context_window") or {}).get("used_percentage")
    short_dir = pathlib.Path(cwd).name or cwd
    branch    = git_branch(cwd)

    rl        = data.get("rate_limits") or {}
    five      = rl.get("five_hour") or {}
    seven     = rl.get("seven_day") or {}
    five_pct  = five.get("used_percentage",  five.get("utilization"))
    seven_pct = seven.get("used_percentage", seven.get("utilization"))
    reset_str = fmt_reset(five.get("resets_at"))

    parts = [BLUE(f"{IC_FOLDER} {short_dir}")]
    if branch:
        parts.append(MAGENTA(f"{IC_BRANCH} {branch}"))
    parts.append(CYAN(f"{IC_ROBOT} {model}"))
    if ctx_pct is not None:
        parts.append(YELLOW(f"{IC_BOLT} {int(ctx_pct)}%"))
    if five_pct is not None:
        parts.append(GREEN(f"{IC_CLOCK} {int(float(five_pct))}%"))
    if seven_pct is not None:
        parts.append(CYAN(f"{IC_CAL} {int(float(seven_pct))}%"))
    if reset_str:
        parts.append(RED(f"{IC_RESET} {reset_str}"))

    sys.stdout.write("  ".join(parts))
    sys.stdout.flush()

if __name__ == "__main__":
    main()
