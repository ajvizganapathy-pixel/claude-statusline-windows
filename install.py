#!/usr/bin/env python3
"""
Claude Code Status Line  -  Windows Installer
==============================================
Run this once from PowerShell, CMD, or Windows Terminal:

    python install.py

Does the following, idempotently:
  1. Cleans up old broken artefacts (statusline-command.bat / .py, etc.)
  2. Copies statusline.py into ~/.claude/
  3. Patches ~/.claude/settings.json with the correct "statusLine" schema
  4. Runs a self-test using a mock JSON payload
  5. Prints clear next-steps

Repo:  https://github.com/ajvizganapathy-pixel/claude-statusline-windows
"""
from __future__ import annotations

import json
import os
import pathlib
import shutil
import subprocess
import sys

REPO_ROOT  = pathlib.Path(__file__).resolve().parent
SRC_SCRIPT = REPO_ROOT / "src" / "statusline.py"
HOME       = pathlib.Path.home()
CLAUDE_DIR = HOME / ".claude"
DST_SCRIPT = CLAUDE_DIR / "statusline.py"
SETTINGS   = CLAUDE_DIR / "settings.json"
PYTHON_EXE = pathlib.Path(sys.executable)

OLD_FILES = [
    "statusline-command.bat",
    "statusline-command.py",
    "statusline-watch.bat",
    "statusline-watch.py",
]

# ── Helpers ───────────────────────────────────────────────────────────────────
def banner(s: str) -> None:
    print("\n" + "═" * 60)
    print(f"   {s}")
    print("═" * 60)

def step(n: int, total: int, s: str) -> None:
    print(f"\n[{n}/{total}] {s}")

def clean_old() -> list[str]:
    removed = []
    for name in OLD_FILES:
        p = CLAUDE_DIR / name
        if p.exists():
            try:
                p.unlink()
                removed.append(str(p))
            except Exception as e:
                print(f"   ⚠  Could not delete {p}: {e}")
    return removed

def copy_renderer() -> None:
    CLAUDE_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(SRC_SCRIPT, DST_SCRIPT)

def patch_settings() -> str:
    if SETTINGS.exists():
        try:
            cfg = json.loads(SETTINGS.read_text(encoding="utf-8"))
        except json.JSONDecodeError:
            bak = SETTINGS.with_suffix(".json.bak")
            shutil.copy2(SETTINGS, bak)
            print(f"   ⚠  Invalid JSON in settings.json — backed up to {bak}")
            cfg = {}
    else:
        cfg = {}

    # Wipe the old (wrong) key if present — root cause of "nothing shows up"
    cfg.pop("statusCommand", None)

    cmd = f'"{PYTHON_EXE}" "{DST_SCRIPT}"'
    cfg["statusLine"] = {
        "type":    "command",
        "command": cmd,
        "padding": 0,
    }
    SETTINGS.write_text(
        json.dumps(cfg, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )
    return cmd

def self_test() -> bool:
    payload = json.dumps({
        "cwd": str(HOME),
        "model":          {"display_name": "Sonnet 4.6"},
        "context_window": {"used_percentage": 73},
        "rate_limits": {
            "five_hour": {"used_percentage": 10,
                          "resets_at": "2026-05-12T19:40:00Z"},
            "seven_day": {"used_percentage": 4},
        },
    }).encode("utf-8")
    try:
        r = subprocess.run(
            [str(PYTHON_EXE), str(DST_SCRIPT)],
            input=payload, capture_output=True, timeout=8,
        )
        out = r.stdout.decode("utf-8", errors="replace")
        err = r.stderr.decode("utf-8", errors="replace")
        if out:
            print("   Rendered output:")
            print("   " + out)
            return True
        print("   ⚠  No output produced.")
        if err:
            print("   STDERR: " + err)
        return False
    except Exception as e:
        print(f"   ✗  Test crashed: {e}")
        return False

# ── Main ──────────────────────────────────────────────────────────────────────
def main() -> None:
    banner("Claude Code Status Line — Windows Installer")
    print(f"   Home       : {HOME}")
    print(f"   Claude dir : {CLAUDE_DIR}")
    print(f"   Python.exe : {PYTHON_EXE}")
    print(f"   Source     : {SRC_SCRIPT}")

    if not SRC_SCRIPT.exists():
        print(f"\n✗  Could not find {SRC_SCRIPT}. Run install.py from the repo root.")
        sys.exit(1)

    step(1, 4, "Cleaning up old broken artefacts …")
    removed = clean_old()
    if removed:
        for p in removed:
            print(f"   ✓  Removed {p}")
    else:
        print("   (nothing to clean)")

    step(2, 4, "Copying renderer to ~/.claude/statusline.py …")
    copy_renderer()
    print(f"   → {DST_SCRIPT}")

    step(3, 4, "Patching settings.json with correct 'statusLine' schema …")
    cmd = patch_settings()
    print(f"   → {SETTINGS}")
    print(f"   command = {cmd}")

    step(4, 4, "Running self-test …")
    ok = self_test()

    banner("Done")
    if ok:
        print("✅  Self-test passed.\n")
    else:
        print("⚠   Self-test produced no output. See docs/TROUBLESHOOTING.md.\n")

    print("Next steps:")
    print("   1. Close every open Claude Code window completely.")
    print("   2. Open a fresh PowerShell / Windows Terminal.")
    print("   3. cd into a real project folder  (not C:\\WINDOWS\\system32).")
    print("   4. Run:  claude")
    print("   5. Accept the workspace-trust prompt when it appears.")
    print("   6. The status bar shows at the bottom on the first tick.\n")
    print("If you see □ boxes instead of icons:")
    print("   → Install a Nerd Font (e.g. JetBrainsMono Nerd Font) and")
    print("     set it as the terminal font.  See docs/FONTS.md\n")

if __name__ == "__main__":
    main()
