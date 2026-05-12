# VS Code Fallback — drive the install through Claude's agent

If `install.py` won't run for any reason (broken Python, locked-down PowerShell, etc.) you can have the **Claude Code extension in VS Code** do the work for you.

## Prerequisites

- VS Code installed
- The **Claude Code** extension installed and signed in
- The folder `C:\Users\<you>\.claude\` open in the VS Code Explorer (so the agent can see the files)

## The prompt

Open the Claude Code agent chat in VS Code and paste this verbatim:

````
I need you to set up a Claude Code statusline on Windows. The previous attempts
created multiple conflicting files that need to be cleaned up first.

Work in this folder: C:\Users\<USERNAME>\.claude\
(Replace <USERNAME> with whatever the actual Windows username is — there are
spaces in mine, handle them.)

═══════════════════════════════════════════════════════════════
TASK 1 — CLEANUP
═══════════════════════════════════════════════════════════════
Delete these old/broken files if they exist in ~/.claude/:
  - statusline-command.bat
  - statusline-command.py
  - statusline-watch.bat
  - statusline-watch.py
  - statusline.py (if it's an old version)
Use PowerShell Remove-Item -Force. Confirm each deletion in your output.

═══════════════════════════════════════════════════════════════
TASK 2 — VERIFY PYTHON
═══════════════════════════════════════════════════════════════
Run:  where.exe python
Capture the first path returned. We need it for settings.json.

═══════════════════════════════════════════════════════════════
TASK 3 — CREATE THE RENDERER
═══════════════════════════════════════════════════════════════
Create exactly ONE file at:  ~/.claude/statusline.py

The script must:
  - Read JSON from stdin (Claude Code's session payload)
  - Enable Windows ANSI colors via ctypes SetConsoleMode
  - Parse: cwd, model.display_name, context_window.used_percentage,
    rate_limits.five_hour.used_percentage,
    rate_limits.five_hour.resets_at,
    rate_limits.seven_day.used_percentage
  - Use pathlib.Path(cwd).name as the folder display name
  - Run `git -C <cwd> symbolic-ref --short HEAD` to get branch
    (silent fail, creationflags=0x08000000 to hide the cmd window)
  - Print ONE line to stdout joined by two spaces:
      1. Folder icon \uf07b + name — ANSI 38;5;39 (blue)
      2. Branch icon \ue0a0 + branch — ANSI 38;5;213 — only if branch exists
      3. Robot icon \uea77 + model — ANSI 38;5;87 (cyan)
      4. Bolt icon \uf0e7 + ctx% — ANSI 38;5;220 — only if ctx present
      5. Clock icon \uf017 + 5hr% — ANSI 38;5;77 (green)
      6. Calendar icon \uf073 + 7day% — ANSI 38;5;87
      7. Reset icon \uf021 + time formatted "h:MM AM/PM" — ANSI 38;5;203
  - Wrap each part: \033[<code>m...\033[0m
  - resets_at may be int epoch OR ISO "2026-05-12T19:40:00Z" — handle both
  - sys.stdout.write() + flush — no print()

═══════════════════════════════════════════════════════════════
TASK 4 — PATCH settings.json
═══════════════════════════════════════════════════════════════
Open ~/.claude/settings.json
  - Preserve ALL existing keys (permissions, effortLevel, theme, etc.)
  - REMOVE "statusCommand" if present  ← this was the original bug
  - ADD or REPLACE "statusLine":
      {
        "type":    "command",
        "command": "\"<PYTHON_PATH>\" \"C:\\Users\\<USERNAME>\\.claude\\statusline.py\"",
        "padding": 0
      }
  - JSON: double all backslashes, escape inner quotes as \"
  - Pretty-print with 2-space indent

═══════════════════════════════════════════════════════════════
TASK 5 — SELF-TEST
═══════════════════════════════════════════════════════════════
Run in PowerShell:

  $payload = '{"cwd":"C:\\Users","model":{"display_name":"Sonnet 4.6"},"context_window":{"used_percentage":73},"rate_limits":{"five_hour":{"used_percentage":10,"resets_at":"2026-05-12T19:40:00Z"},"seven_day":{"used_percentage":4}}}'
  $payload | & "<PYTHON_PATH>" "C:\Users\<USERNAME>\.claude\statusline.py"

Show me the literal output. It should be a coloured single line.

═══════════════════════════════════════════════════════════════
TASK 6 — REPORT
═══════════════════════════════════════════════════════════════
Summarise:
  - Files deleted
  - Python path detected
  - statusline.py file size in bytes
  - The new "statusLine" block from settings.json (NOT the whole file)
  - Self-test output verbatim
  - My next steps

CONSTRAINTS:
  - No .bat files. Call python.exe directly from settings.json.
  - No .ps1 files.
  - Never write "statusCommand" — the key is "statusLine" (object).
  - Quote every path that contains spaces.

Start with TASK 1.
````

## What to expect

The agent will:
1. List the files it's deleting
2. Echo the Python path it found
3. Write the new `statusline.py` with the exact contents above
4. Patch `settings.json` carefully, preserving every other key
5. Run the self-test and show you the rendered line

If the self-test prints a coloured line, you're done — close all Claude Code windows, open a fresh PowerShell, `cd` into a project folder, run `claude`, and accept the workspace-trust prompt.
