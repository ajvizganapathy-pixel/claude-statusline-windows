#!/usr/bin/env python3
"""
Claude Code Status Line  -  Windows Uninstaller
================================================
Run from PowerShell:

    python uninstall.py

Removes the renderer and clears the "statusLine" key from settings.json.
Leaves the rest of settings.json untouched.
"""
import json
import pathlib

HOME       = pathlib.Path.home()
CLAUDE_DIR = HOME / ".claude"
SCRIPT     = CLAUDE_DIR / "statusline.py"
SETTINGS   = CLAUDE_DIR / "settings.json"

print("\n══════════════════════════════════════════════════════════")
print("   Claude Code Status Line — Uninstaller")
print("══════════════════════════════════════════════════════════")

if SCRIPT.exists():
    SCRIPT.unlink()
    print(f"✓  Removed {SCRIPT}")
else:
    print(f"·  {SCRIPT} not found (already clean)")

if SETTINGS.exists():
    try:
        cfg = json.loads(SETTINGS.read_text(encoding="utf-8"))
        changed = False
        if "statusLine"    in cfg: cfg.pop("statusLine");    changed = True
        if "statusCommand" in cfg: cfg.pop("statusCommand"); changed = True
        if changed:
            SETTINGS.write_text(
                json.dumps(cfg, indent=2, ensure_ascii=False),
                encoding="utf-8",
            )
            print(f"✓  Cleared statusLine entries from {SETTINGS}")
        else:
            print(f"·  No statusLine entries in {SETTINGS}")
    except Exception as e:
        print(f"⚠   Could not patch settings.json: {e}")

print("\nDone. Restart Claude Code to apply.\n")
