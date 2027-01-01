#!/usr/bin/env bash
# Checks that every scenario of an OpenSpec change is covered. Prints only the problems.
#   tasks: each new or changed scenario (its block differs from the main spec) is named, in double quotes,
#          by a task of tasks.md, and every
#          "## " group heading has its "> Model:" line (skipped when no group has one: a flat list)
#   tests: each scenario's name stands in the title of a test; what counts as one is in test_titles.py
# Usage, from the project root: bash check_scenarios.sh <change-name> tasks|tests
dir="openspec/changes/$1"
[ -d "$dir" ] || { echo "no change: $dir"; exit 1; }
scenarios() {
  find "$dir/specs" -name spec.md -exec grep -h '^#### Scenario:' {} + 2>/dev/null \
    | tr -d '\r' | sed 's/^#### Scenario: *//; s/ *$//'
}
# The names of the scenarios whose text is not the same in the main spec.
changed() {
  find "$dir/specs" -name spec.md | while IFS= read -r f; do
    main="openspec/specs/${f#"$dir/specs/"}"
    [ -f "$main" ] || main=/dev/null
    awk '
      function flush() {
        if (name != "") {
          if (from == "main") known[name] = body
          else if (!(name in known) || known[name] != body) print name
        }
        name = ""; body = ""
      }
      FNR == 1 { flush(); from = side }
      { sub(/\r$/, ""); sub(/[ \t]+$/, "") }
      /^#### Scenario:/ { flush(); name = $0; sub(/^#### Scenario: */, "", name); next }
      /^(#|##|###|####) / { flush(); next }
      name != "" && $0 != "" { body = body $0 "\n" }
      END { flush() }' side=main "$main" side=delta "$f"
  done
}
[ -n "$(scenarios)" ] || { echo "no scenarios in $dir/specs"; exit 1; }
case "$2" in
  tasks)
    [ -f "$dir/tasks.md" ] || { echo "no tasks: $dir/tasks.md"; exit 1; }
    changed | while IFS= read -r s; do
      grep -qF -- "\"$s\"" "$dir/tasks.md" || echo "uncovered: $s"
    done
    grep -q '^> Model:' "$dir/tasks.md" && tr -d '\r' < "$dir/tasks.md" | awk '
      /^## / { if (h != "" && !m) print "no model line: " h; h = $0; m = 0 }
      /^> Model:/ { m = 1 }
      END { if (h != "" && !m) print "no model line: " h }'
    ;;
  tests)
    here="$(dirname "$0")"
    scenarios | bash "$here/py.sh" "$here/test_titles.py" || { echo "the check did not run"; exit 1; }
    ;;
  *) echo "usage: check_scenarios.sh <change-name> tasks|tests"; exit 1 ;;
esac
exit 0
