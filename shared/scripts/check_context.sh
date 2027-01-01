#!/usr/bin/env bash
# Checks the `## Context` pointers of a brief: every line is "- `<path>` → `<anchor>` ...",
# the path exists and the anchor is literal text inside it. A line "... — as is: <fact>" quotes
# the source: it has at least one text in backticks, and each of them stands in the file
# (spaces and line breaks do not count). Prints only the problems.
# Usage, from the project root: bash check_context.sh <brief.md>
brief="$1"
[ -f "$brief" ] || { echo "no brief: $brief"; exit 1; }
ctx() { sed -n '/^## Context/,/^## /p' "$brief" | grep '^- '; }
flat() { LC_ALL=C tr -d '[:space:]'; }
pointer='^- `[^`]+` → `[^`]+`'
ctx | grep -vE "$pointer" | sed 's/^/malformed: /'
# A line is split at its backticks: "- ", path, " → ", anchor, words, quote, words, quote...
ctx | grep -E "$pointer" | while IFS='`' read -r -a part; do
  p="${part[1]}" a="${part[3]}"
  [ -e "$p" ] || { echo "missing: $p"; continue; }
  grep -qF -- "$a" "$p" || echo "anchor not found: $p → $a"
  case "${part[4]}" in *"as is:"*) ;; *) continue ;; esac
  [ "${#part[@]}" -gt 5 ] || echo "nothing quoted: $p → $a"
  for ((i = 5; i < ${#part[@]}; i += 2)); do
    flat < "$p" | grep -cF -- "$(printf '%s' "${part[i]}" | flat)" > /dev/null || echo "not in the file: $p → ${part[i]}"
  done
done
exit 0
