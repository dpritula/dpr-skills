#!/usr/bin/env bash
# Checks the `## Context` pointers of a brief: every line is "- `<path>` → `<anchor>` ...",
# the path exists and the anchor is literal text inside it. Prints only the problems.
# Usage, from the project root: bash check_context.sh <brief.md>
brief="$1"
[ -f "$brief" ] || { echo "no brief: $brief"; exit 1; }
ctx() { sed -n '/^## Context/,/^## /p' "$brief" | grep '^- '; }
ctx | grep -vE '^- `[^`]+` → `[^`]+`' | sed 's/^/malformed: /'
ctx | sed -nE 's/^- `([^`]+)` → `([^`]+)`.*/\1\t\2/p' \
  | while IFS=$'\t' read -r p a; do
      [ -e "$p" ] || { echo "missing: $p"; continue; }
      grep -qF -- "$a" "$p" || echo "anchor not found: $p → $a"
    done
exit 0
