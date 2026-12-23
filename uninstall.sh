#!/usr/bin/env bash
# uninstall.sh: removes everything install.sh added, and puts your theme back first. No sudo.
set -uo pipefail
DEST="${XDG_DATA_HOME:-$HOME/.local/share}/mainframe"
ST="${XDG_STATE_HOME:-$HOME/.local/state}/mainframe"
[ -f "$ST/on" ] && "$DEST/bin/mainframe" off       # log off first, so your old theme + screensaver come back
omarchy plugin remove raum.mainframe --yes >/dev/null 2>&1 || rm -rf "$HOME/.config/omarchy/plugins/raum.mainframe"
rm -rf "$HOME/.config/omarchy/themes/mainframe" "$DEST" "$ST"
[ -L "$HOME/.local/bin/mainframe" ] && rm -f "$HOME/.local/bin/mainframe"
echo "Mainframe removed. Nobody saw anything. 🕶️"
