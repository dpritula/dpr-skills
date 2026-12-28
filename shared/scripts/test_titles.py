#!/usr/bin/env python3
"""Reads scenario names from standard input, one per line, and prints "no test: <name>" for each one
that stands in no test title. Called by check_scenarios.sh, from the project root.

Searched: tracked and new files with "test" or "spec" in the path, openspec/ and Markdown aside.
A title is
  a string    it("..."), test, describe, context, t.Run("..."), .each(...)("..."), DisplayName, TEST_CASE:
              it holds the scenario's name as written
  a function  def test_..., func Test..., or one marked @Test, [Fact], #[test]:
              it holds the name's letters and digits; case, spaces and punctuation do not count
  a Gherkin   Scenario: line of a .feature file
Comments, other strings, test bodies and todo tests do not count. A title built at run time (a variable,
a joined string, a "name" field of a table) is not seen: its scenario is reported.
"""
import re, subprocess, sys
from pathlib import Path

HASH = {".py", ".rb", ".ex", ".exs", ".sh", ".bats", ".ps1", ".coffee", ".cr", ".pl", ".t", ".r"}
NO_PARENS = {".rb", ".ex", ".exs", ".bats", ".coffee", ".cr", ".ps1"}
BACKTICKS = {".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".mts", ".cts", ".vue", ".svelte", ".go"}

CALL = (r"(?<![\w.$-])(?:[fx]?(?:it|describe|context)|test|testWidgets|suite|group|specify|scenario|feature|should"
        r"|TEST_CASE|SCENARIO|SECTION|(?:t|b|s|suite)\.(?:Run|test|it))")
MARK = r"@\w*Test\w*|\[(?:Fact|Theory|Test\w*)\b|\#\[[\w:]*(?:test|Test)\w*"


def scanner(ext):
    """One pattern whose alternatives are tried at each position, so a title inside a comment
    or inside another string is swallowed with it."""
    comment = r"\#(?!\[)[^\n]*" if ext in HASH else r"//[^\n]*|/\*.*?\*/"
    if ext == ".php":
        comment += r"|\#(?!\[)[^\n]*"
    if ext == ".ps1":
        comment = r"<\#.*?\#>|" + comment
    string = r'"""(?:\\.|[^\\])*?"""|' + r"'''(?:\\.|[^\\])*?'''|" if ext != ".go" else ""
    string += r'"(?:\\.|[^"\\\n])*"|' + r"'(?:\\.|[^'\\\n])*'"
    if ext in BACKTICKS:
        string += r"|`(?:\\.|[^`\\])*`"
    gap = r"(?:\s*\(\s*|[ \t]+)" if ext in NO_PARENS else r"\s*\(\s*"
    flags = re.S | re.X | (re.I if ext == ".ps1" else 0)
    return re.compile(rf"""
        (?P<comment>{comment})
      | (?P<each>{CALL}(?:\.\w+)*\.(?:each|for)\b)
      | {CALL}(?:\.(?!todo\b)\w+)*(?:<[^<>()]*>)?{gap}(?P<call>{string})
      | (?:\)|(?<=`))\s*\(\s*(?P<table>{string})
      | (?:@DisplayName\s*\(\s*|\bDisplayName\s*=\s*|@Test\s*\(\s*|\bTestDox\s*\(\s*)[@$]?(?P<display>{string})
      | (?P<mark>{MARK})
      | \bTEST(?:_F|_P)?\s*\(\s*\w+\s*,\s*(?P<macro>\w+)
      | \b(?:def|fun|func|fn|function|void|Task(?:<\w+>)?)\s+(?:\([^()]*\)\s*)?(?:(?P<function>\w+)|`(?P<quoted>[^`\n]+)`)
      | {string}
    """, flags)


SCANNERS = {}


def titles(path):
    """The titles of a file: (strings, function names)."""
    text = path.read_bytes().decode("utf-8-sig", "replace").replace("\r\n", "\n")
    ext = path.suffix.lower()
    if ext == ".feature":
        return re.findall(r"^\s*(?:Scenario(?: Outline| Template)?|Example):[ \t]*(.*)", text, re.M), []
    if ext not in SCANNERS:
        SCANNERS[ext] = scanner(ext)
    strings, functions = [], []
    each = marked = False
    for m in SCANNERS[ext].finditer(text):
        kind = m.lastgroup
        if kind == "each":
            each = True
        elif kind == "mark":
            marked = True
        elif kind in ("call", "display") or kind == "table" and each:
            strings.append(re.sub(r"\\(.)", r"\1", m[kind].strip("\"'`"), flags=re.S))
            each = each and kind != "table"
        elif kind == "macro":
            functions.append(m[kind])
        elif kind in ("function", "quoted"):
            if marked or re.match("_*test", m[kind], re.I):
                functions.append(m[kind])
            marked = False
    return strings, functions


def plain(name):
    return re.sub(r"[\W_]+", "", name).casefold()


def main():
    wanted = [line.strip() for line in sys.stdin.buffer.read().decode("utf-8").splitlines() if line.strip()]
    res = subprocess.run(["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--",
                          ":(icase)*test*", ":(icase)*spec*", ":!openspec"], stdout=subprocess.PIPE)
    if res.returncode:
        return 1
    strings, functions = [], []
    for name in sorted(set(res.stdout.decode("utf-8", "surrogateescape").split("\0")) - {""}):
        path = Path(name)
        if path.is_file() and path.suffix.lower() not in (".md", ".mdx"):
            found = titles(path)
            strings += found[0]
            functions += [plain(f) for f in found[1]]
    for name in wanted:
        key = plain(name)
        if not any(name in s for s in strings) and not (key and any(key in f for f in functions)):
            sys.stdout.buffer.write(f"no test: {name}\n".encode("utf-8"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
