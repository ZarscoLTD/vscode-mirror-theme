# ZARSX Mirror Theme

A calm dark theme with frosted-glass blues by ZARSX - the same look as the Mirror theme of ZARSX apps.

## Use it
Command Palette > **Preferences: Color Theme** > **ZARSX Mirror**.

## Main colours
| Part | Colour |
|---|---|
| editor.background | `#0d1220` |
| editor.foreground | `#bbbebf` |
| sideBar.background | `#111a2c` |
| activityBar.background | `#0f1727` |
| focusBorder | `#7dd3fc99` |
| button.background | `#2f7cf6` |
| statusBar.background | `#0f1727` |

## Install
Marketplace / Open VSX: search "ZARSX Mirror Theme". From a file: `code --install-extension zarsx-mirror-theme-1.0.1.vsix`.

## Build
`python3 scripts/make-theme.py` regenerates themes/, then `npx @vscode/vsce package`.
