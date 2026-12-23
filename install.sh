#!/usr/bin/env bash
# install.sh: puts Mainframe into your own folders. No sudo, nothing system-wide.
#   ./install.sh        asks first
#   ./install.sh -y     doesn't ask
# Read it before you run it. It's short on purpose.
set -euo pipefail
SRC="$(cd "$(dirname "$0")" && pwd)"
DEST="${XDG_DATA_HOME:-$HOME/.local/share}/mainframe"
BIN="$HOME/.local/bin"
THEME="$HOME/.config/omarchy/themes/mainframe"
PLUGIN="$HOME/.config/omarchy/plugins/raum.mainframe"
G=$'\033[92m'; D=$'\033[2m'; X=$'\033[0m'

command -v omarchy >/dev/null || { echo "Mainframe is made for Omarchy (https://omarchy.org). 'omarchy' wasn't found."; exit 1; }
cat <<MSG
${G}MAINFRAME installer${X}  ${D}(hacks absolutely nothing)${X}
This will write:
  $DEST/     the command, its toys and sounds
  $BIN/mainframe   a link to the command
  $THEME/   the theme (replacing any theme of yours called "mainframe")
  $PLUGIN/   the bar button, which it then puts on your bar
No sudo. Undo it all with ./uninstall.sh
MSG
if [ "${1:-}" != "-y" ]; then read -rp "Jack in? [y/N] " a; [[ $a == [yY]* ]] || { echo "Maybe next time, hacker."; exit 0; }; fi

mkdir -p "$DEST" "$BIN" "$(dirname "$THEME")" "$(dirname "$PLUGIN")"
rm -rf "$DEST/bin" "$DEST/lib" "$DEST/sounds"; cp -r "$SRC/bin" "$SRC/lib" "$SRC/sounds" "$DEST/"
chmod +x "$DEST/bin/mainframe" "$DEST/lib/"*.py
ln -sfn "$DEST/bin/mainframe" "$BIN/mainframe"
rm -rf "$THEME"; cp -r "$SRC/theme" "$THEME"
rm -rf "$PLUGIN"; cp -r "$SRC/plugin/raum.mainframe" "$PLUGIN"
# "enable" both switches the plugin on and places it (a previous uninstall may have left it disabled).
omarchy plugin enable raum.mainframe --section right >/dev/null 2>&1 \
  || omarchy bar put raum.mainframe --section right >/dev/null 2>&1 \
  || echo "${D}(couldn't add the bar button automatically: run 'omarchy plugin enable raum.mainframe')${X}"
case ":$PATH:" in *":$BIN:"*) ;; *) echo "${D}note: $BIN isn't on your PATH yet; add it, or run $BIN/mainframe${X}" ;; esac
echo "${G}Installed.${X} Try: ${G}mainframe on${X}  ·  ${G}mainframe -h${X}  ·  or click the hat-and-sunglasses on your bar."
