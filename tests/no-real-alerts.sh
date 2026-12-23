#!/usr/bin/env bash
# Fails if any Mainframe message could be mistaken for a real warning. Run before every release.
cd "$(dirname "$0")/.."
BAD='virus|malware|ransom|encrypt|decrypt your|infected|disk|drive|file|delet(e|ed|ing) your|update|upgrade|password (expired|reset)|account|payment|credit card|bitcoin|call (us|support)|microsoft|apple|google|windows|security (warning|alert)|system (error|failure)|critical|battery|reboot|restart now|click here|download'
fail=0
while IFS= read -r line; do
  [[ $line == \#* || -z $line ]] && continue
  if grep -qiE "$BAD" <<<"$line"; then echo "TOO REAL: $line"; fail=1; fi
  [[ $line == *"|"* ]] || { echo "NO PUNCHLINE: $line"; fail=1; }
done < lib/consequences.txt
[ $fail = 0 ] && echo "ok: every consequence is ridiculous and has a punchline" ; exit $fail
