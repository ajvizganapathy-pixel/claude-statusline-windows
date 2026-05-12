# Nerd Font setup

The status line uses Nerd Font glyphs for icons (folder, branch, robot, etc.). Without a Nerd Font, you'll see boxes (□) where the icons should be.

## Install JetBrainsMono Nerd Font

1. Download the zip from **[nerdfonts.com/font-downloads](https://www.nerdfonts.com/font-downloads)** → search **JetBrainsMono Nerd Font**.
2. Extract the zip anywhere.
3. Select these three `.ttf` files (the rest are optional):
   - `JetBrainsMonoNerdFont-Regular.ttf`
   - `JetBrainsMonoNerdFont-Bold.ttf`
   - `JetBrainsMonoNerdFont-Italic.ttf`
4. Right-click → **Install for all users**.

## Apply it in Windows Terminal

1. Open **Windows Terminal** → top-bar `⌵` → **Settings**.
2. Pick your profile (PowerShell / Command Prompt / etc.) on the left.
3. Go to **Appearance** → **Font face** → type:
   ```
   JetBrainsMono Nerd Font
   ```
4. Click **Save**.
5. **Close every terminal window** and reopen — the change doesn't apply to existing tabs.

## Other supported Nerd Fonts

Any of these work just as well — pick whichever you like:

- **CaskaydiaCove Nerd Font** (looks like Cascadia Code)
- **FiraCode Nerd Font** (great ligatures)
- **Hack Nerd Font** (clean, compact)
- **MesloLGS Nerd Font** (the oh-my-zsh classic)

## Verify the font is working

In the terminal you just configured, run:

```powershell
python -c "print('\uf07b \ue0a0 \uea77 \uf0e7')"
```

You should see four icons: folder, branch, robot, bolt. If you see four boxes, the font isn't applied — re-check the **Appearance → Font face** field exactly.
