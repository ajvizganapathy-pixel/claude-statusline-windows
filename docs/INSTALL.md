# Install Guide

## TL;DR

```powershell
git clone https://github.com/ajvizganapathy-pixel/claude-statusline-windows.git
cd claude-statusline-windows
python install.py
```

Then **close every Claude Code window**, open a fresh PowerShell, `cd` into a project folder, run `claude`, and accept the workspace-trust prompt.

---

## What the installer touches

| File | What happens |
|------|--------------|
| `~/.claude/statusline-command.bat` | **Deleted** if it exists (legacy from older tutorials) |
| `~/.claude/statusline-command.py`  | **Deleted** if it exists (legacy) |
| `~/.claude/statusline-watch.bat`   | **Deleted** if it exists (legacy) |
| `~/.claude/statusline-watch.py`    | **Deleted** if it exists (legacy) |
| `~/.claude/statusline.py`          | **Created / overwritten** with the renderer from this repo |
| `~/.claude/settings.json`          | **Patched** — `statusLine` object added/replaced; everything else preserved |

A backup is made at `settings.json.bak` if the existing file is unparseable.

---

## Manual install (if you don't want to run the installer)

1. Copy `src/statusline.py` to `%USERPROFILE%\.claude\statusline.py`
2. Find your full Python path: `where.exe python`
3. Open `%USERPROFILE%\.claude\settings.json` in any editor
4. Remove any existing `"statusCommand": "..."` entry
5. Add the following object (paths must be quoted because of spaces):

```json
{
  "statusLine": {
    "type":    "command",
    "command": "\"C:/Python312/python.exe\" \"C:/Users/YOUR_USERNAME/.claude/statusline.py\"",
    "padding": 0
  }
}
```

> **JSON gotcha:** backslashes must be escaped (`\\`) or use forward slashes. Double-quotes around paths must also be escaped (`\"`).

6. Save, restart Claude Code, accept the workspace-trust prompt.

---

## Verify it works

```powershell
# Pipe a fake payload into your installed script
$payload = '{"cwd":"C:\\Users","model":{"display_name":"Sonnet 4.6"},"context_window":{"used_percentage":42}}'
$payload | python "$env:USERPROFILE\.claude\statusline.py"
```

You should see a single coloured line. If you do, the install succeeded.

---

## Uninstall

```powershell
python uninstall.py
```

Or manually delete `~/.claude/statusline.py` and remove the `statusLine` key from `~/.claude/settings.json`.
