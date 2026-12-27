#!/usr/bin/env bash
# Runs a Python script with the first Python 3.8+ that really works. The name differs between systems:
# many macOS and Linux systems have only `python3`, and on Windows `python3` can be an empty stub
# of the Microsoft Store, so each candidate is run, not just looked up.
# Usage: bash py.sh <script.py> [arguments]
for py in python3 python "py -3"; do
  # $py is unquoted on purpose: "py -3" is a command with an argument.
  if $py -c 'import sys; sys.exit(sys.version_info < (3, 8))' </dev/null >/dev/null 2>&1; then
    exec $py "$@"
  fi
done
echo "py.sh: no working Python 3.8 or newer (tried python3, python, py -3)" >&2
exit 127
