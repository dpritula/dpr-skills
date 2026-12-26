#!/usr/bin/env bash
# Checks that every scenario of an OpenSpec change is covered. Prints only the problems.
#   tasks: each scenario is named, in double quotes, by a task of tasks.md, and every
#          "## " group heading has its "> Model:" line (skipped when no group has one: a flat list)
#   tests: each scenario's name occurs in a tracked or new file with "test" or "spec" in its path, openspec/ aside
# Usage, from the project root: bash check_scenarios.sh <change-name> tasks|tests
dir="openspec/changes/$1"
[ -d "$dir" ] || { echo "no change: $dir"; exit 1; }
scenarios() {
  find "$dir/specs" -name spec.md -exec grep -h '^#### Scenario:' {} + 2>/dev/null \
    | tr -d '\r' | sed 's/^#### Scenario: *//; s/ *$//'
}
[ -n "$(scenarios)" ] || { echo "no scenarios in $dir/specs"; exit 1; }
case "$2" in
  tasks)
    [ -f "$dir/tasks.md" ] || { echo "no tasks: $dir/tasks.md"; exit 1; }
    scenarios | while IFS= read -r s; do
      grep -qF -- "\"$s\"" "$dir/tasks.md" || echo "uncovered: $s"
    done
    grep -q '^> Model:' "$dir/tasks.md" && tr -d '\r' < "$dir/tasks.md" | awk '
      /^## / { if (h != "" && !m) print "no model line: " h; h = $0; m = 0 }
      /^> Model:/ { m = 1 }
      END { if (h != "" && !m) print "no model line: " h }'
    ;;
  tests)
    scenarios | while IFS= read -r s; do
      git grep --untracked -qF -e "$s" -- '*test*' '*spec*' ':!openspec' || echo "no test: $s"
    done
    ;;
  *) echo "usage: check_scenarios.sh <change-name> tasks|tests"; exit 1 ;;
esac
exit 0
