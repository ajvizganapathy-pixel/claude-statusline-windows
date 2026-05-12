<div align="center">

# 🪟 Claude Code Status Line · Windows

**A native Python status line for Claude Code on Windows — no Bash, no jq, no WSL.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Windows](https://img.shields.io/badge/platform-Windows-0078D6?logo=windows&logoColor=white)](#)
[![Claude Code v2.1+](https://img.shields.io/badge/Claude%20Code-v2.1+-D97757)](https://claude.com/code)

<img src="assets/preview.svg" alt="Status line preview" width="720">

</div>

---

## ✨ What it does

Adds a colourised, glanceable status bar to the bottom of every Claude Code session — exactly the same look as the macOS reference build, but running natively on **Windows PowerShell, CMD, or Windows Terminal**.

It shows, left to right:

| Icon | Field | Description |
|------|-------|-------------|
|  | **Folder** | Basename of the current working directory |
|  | **Git branch** | Current `HEAD` of the repo if one is present |
|  | **Model** | Active Claude model (e.g. *Sonnet 4.6*) |
|  | **Context** | Percentage of context window used |
|  | **5-hour** | Percentage of the rolling 5-hour quota used |
|  | **7-day** | Percentage of the rolling 7-day quota used |
|  | **Reset** | Local time the 5-hour quota resets |

---

## 🚀 Quick install

```powershell
# 1. Clone or download this repo
git clone https://github.com/ajvizganapathy-pixel/claude-statusline-windows.git
cd claude-statusline-windows

# 2. Run the installer (uses your current Python)
python install.py

# 3. Restart Claude Code in a fresh PowerShell window
claude
```

The installer:
- Cleans up the old broken `statusline-command.bat` / `.py` files that earlier guides left behind
- Copies `src/statusline.py` to `~/.claude/statusline.py`
- Patches `~/.claude/settings.json` with the **correct** schema
- Runs a self-test so you can verify the output renders before opening Claude Code

> **Note** — if the self-test prints a coloured line, you're done. If you only see boxes (□) instead of icons, install a Nerd Font (see [docs/FONTS.md](docs/FONTS.md)).

---

## 📋 Requirements

- **Windows 10 / 11** (anything that supports VT100 ANSI in the console)
- **Python 3.8+** on your PATH
- **Claude Code v2.1+** (the `statusLine` config key was added in v1.0.71)
- **A Nerd Font** for the icons — *recommended but optional*

---

## 🛟 Troubleshooting

The single most common bug — and probably the reason you're reading this — is that older tutorials used the key `"statusCommand"`. **This silently does nothing.** The correct schema is:

```json
{
  "statusLine": {
    "type":    "command",
    "command": "\"C:/Python312/python.exe\" \"C:/Users/<you>/.claude/statusline.py\"",
    "padding": 0
  }
}
```

For a full diagnostic walkthrough — including the workspace-trust prompt, font issues, and the path-with-spaces gotcha — see **[docs/TROUBLESHOOTING.md](docs/TROUBLESHOOTING.md)**.

---

## 🧰 Fallback: use VS Code if Python fails

If the Python script refuses to run for any reason, you can drive the whole setup through the **Claude Code extension inside VS Code**. A copy-paste-ready agent prompt is in **[docs/VSCODE_FALLBACK.md](docs/VSCODE_FALLBACK.md)** — it tells the in-VS-Code Claude agent to do the cleanup, file creation, and `settings.json` patching for you.

---

## 📁 Repo layout

```
claude-statusline-windows/
├── src/
│   └── statusline.py           ← the renderer (runs on every tick)
├── docs/
│   ├── INSTALL.md              ← step-by-step install guide
│   ├── TROUBLESHOOTING.md      ← diagnostic flowchart
│   ├── FONTS.md                ← Nerd Font setup
│   └── VSCODE_FALLBACK.md      ← drive the install through VS Code's Claude agent
├── examples/
│   └── settings.example.json   ← a complete reference settings.json
├── assets/
│   └── preview.svg             ← the banner image
├── index.html                  ← landing page (host on GitHub Pages)
├── install.py                  ← one-shot installer
├── uninstall.py                ← clean removal
├── LICENSE                     ← MIT
└── README.md
```

---

## 🌐 GitHub Pages landing page

`index.html` is a self-contained landing page you can host for free on GitHub Pages:

1. Push the repo to GitHub
2. **Settings → Pages → Source:** `Deploy from a branch` · **Branch:** `main` · **Folder:** `/ (root)`
3. Your page is live at `https://<you>.github.io/claude-statusline-windows/`

---

## 🤝 Contributing

Pull requests welcome. If you hit a bug or want a new field on the bar, open an issue.

---

## 📜 License

MIT — see [LICENSE](LICENSE).

Built by **[@ajvizganapathy-pixel](https://github.com/ajvizganapathy-pixel)** for the Claude Code community on Windows.
