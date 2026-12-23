#!/usr/bin/env bash
# Runs only while you're jacked in. Every 5-15 minutes: one ridiculous scare, then its punchline seconds later.
# Every message is labeled MAINFRAME, so it can never be mistaken for a real warning. Stops by itself when you log off.
LIST=$1 FLAG=$2 FIRST=${3:-}
note() { notify-send -a "MAINFRAME" -u low "🕶️ MAINFRAME //" "$1" 2>/dev/null; }
one() {
  local L line; mapfile -t L < <(grep -v '^#' "$LIST" | grep '|')
  [ ${#L[@]} -gt 0 ] || return
  line=${L[RANDOM % ${#L[@]}]}
  note "$(sed 's/ *|.*//' <<<"$line")"; sleep $((4 + RANDOM % 3))
  note "$(sed 's/^[^|]*| *//' <<<"$line")"
}
[ "$FIRST" = now ] && { one; exit 0; }
sleep $((120 + RANDOM % 180))
while [ -f "$FLAG" ]; do one; sleep $((300 + RANDOM % 600)); done
