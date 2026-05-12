# Troubleshooting

Work through these in order. ~90 % of issues are caused by the first three.

---

## 1. The status line never appears

### Cause A — Wrong key in `settings.json`

The most common bug. Older guides (and even some AI-generated ones) write:

```json
"statusCommand": "..."   ← WRONG. Silently ignored.
```

The correct schema is:

```json
"statusLine": {
  "type":    "command",
  "command": "...",
  "padding": 0
}
```

**Fix:** Run `python install.py` again — it strips the wrong key and writes the right one.

### Cause B — Workspace trust not accepted

When Claude Code first sees a `statusLine` command for a directory, it shows a trust prompt. If you decline (or never see it), the status line silently shows `statusline skipped · restart to fix`.

**Fix:** restart Claude Code, accept the prompt, then send any message. The bar should appear on the next tick.

### Cause C — `claude` was launched from `C:\WINDOWS\system32`

This is what happens when you click the Windows "Run" shortcut or open a fresh CMD as administrator. Claude Code will work but the trust scope is wrong.

**Fix:**

```powershell
cd C:\Users\<you>\Desktop\my-project
claude
```

---

## 2. The bar shows boxes (□□□) instead of icons

You don't have a Nerd Font installed, or your terminal isn't using one.

**Fix:** see [FONTS.md](FONTS.md).

---

## 3. The bar appears but data is missing (e.g. no 5-hour %)

The `rate_limits` block only exists on Claude Code v1.2.80 and later, and only for Pro/Max accounts with OAuth.

```powershell
claude --version
```

If you're below v1.2.80, run:

```powershell
npm i -g @anthropic-ai/claude-code
```

---

## 4. Self-test produces no output

Test the renderer directly:

```powershell
$payload = '{"cwd":"C:\\Users","model":{"display_name":"Test"},"context_window":{"used_percentage":50}}'
$payload | python "$env:USERPROFILE\.claude\statusline.py"
```

| Symptom | Fix |
|---------|-----|
| `'python' is not recognized` | Add Python to PATH, or use the full path |
| `ImportError: ctypes` | You're on an unusual Python build — try the stock python.org distribution |
| Garbled ANSI escapes printed literally | Use Windows Terminal, PowerShell 7, or any modern emulator |
| Empty output | Re-run the installer — the renderer was overwritten or corrupted |

---

## 5. Path-with-spaces errors

If your Windows username has a space (e.g. `ANJAN GANAPATHY K`), the `command` in `settings.json` MUST quote both the Python path and the script path:

```json
"command": "\"C:/Users/ANJAN GANAPATHY K/AppData/Local/Programs/Python/Python312/python.exe\" \"C:/Users/ANJAN GANAPATHY K/.claude/statusline.py\""
```

The installer does this automatically; only relevant if you're hand-editing.

---

## 6. Diagnostic checklist (copy-paste)

```powershell
# 1. Where is python?
where.exe python

# 2. Does the renderer exist?
Test-Path "$env:USERPROFILE\.claude\statusline.py"

# 3. Does settings.json have the right key?
Get-Content "$env:USERPROFILE\.claude\settings.json" | Select-String "statusLine"

# 4. What version of Claude Code?
claude --version

# 5. Render a sample line
'{"cwd":"C:\\Users","model":{"display_name":"Sonnet 4.6"},"context_window":{"used_percentage":12}}' | python "$env:USERPROFILE\.claude\statusline.py"
```

If all five pass and the bar still doesn't show, fall back to the [VS Code agent route](VSCODE_FALLBACK.md).
