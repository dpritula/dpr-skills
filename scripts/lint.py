#!/usr/bin/env python3
"""Checks the skills, the shared rules and the docs of this repository. Run it before each commit.

  paths       every file a skill, a shared rule or a subagent names exists
  sections    every section named as `file.md` → Section exists in that file
  personal    no e-mails, no home folders, no word of ~/.claude/dpr/denylist.txt
              (but the copyright line of LICENSE may name the owner)
  repeats     no paragraph stands in two skills, or in a skill and in shared/
  size        no SKILL.md is over the limit
  readme      every skill has its row in the table of README.md, and the reverse
  profile     profile.example.md has the headings of ~/.claude/dpr/profile.md

Known repeats are listed in scripts/lint_exceptions.txt. The denylist (one word or
phrase per line, # for comments) stays outside the repository: it would itself
publish the names. Without it, or without a profile, that check is skipped with a warning.

Usage: bash shared/scripts/py.sh scripts/lint.py    Exit code: 0 clean, 1 errors found.
"""
import collections, os, re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HOME = Path.home() / ".claude" / "dpr"
EXCEPTIONS = "scripts/lint_exceptions.txt"

MAX_LINES, MAX_WORDS = 200, 3000  # of a SKILL.md
MIN_REPEAT = 60                   # characters; shorter lines may repeat

# Files that exist in the project a skill works on, or in its work folder, never here.
# A name missing both here and in the repository is an error, so a typo is caught.
PROJECT_FILES = set("""
CLAUDE.md README.md ~/.claude/CLAUDE.md ~/.claude/dpr/profile.md .github/pull_request_template.md
docs/idea.md docs/idea-research.md docs/discovery.md docs/roadmap.md discovery.md
docs/design.md docs/release.md docs/releases.md state.md docs/prototype/dialogues.md draft.md
proposal.md design.md tasks.md openspec/changes/walking-skeleton/grilling.md
.dpr/journal.md spike.md findings.md questions.md plan.md baseline.md live-log.md rollout.md rollout-done.md redesign.md research/own-ideas.md research/scout.md
""".split())
# The same for headings named alone: examples, and sections written into a pull request or a report.
PROJECT_SECTIONS = {"Runs", "Requirement: Run preflight", "Live changes", "For the economics", "Revision"}
# The user's own files beside the installed shared/, and the copy install.py makes.
USER_FILES = {"profile.md", "token-log.jsonl", "retro.jsonl", "denylist.txt", "repo"}
# Files of this repository a skill names by their path from the root.
ROOT_FILES = {"profile.example.md", "docs/principles.md", "docs/backlog.md"}

PATH = r"[^`\s]+\.(?:md|py|sh|ps1)"
errors, warnings = [], []


def error(check, where, text):
    errors.append(f"{where}: [{check}] {text}")


def list_files():
    """Tracked and new files, without ignored ones; names in their exact case."""
    try:
        out = subprocess.run(["git", "-C", str(ROOT), "ls-files", "-coz", "--exclude-standard"],
                             capture_output=True, check=True).stdout.decode("utf-8")
        names = {n for n in out.split("\0") if n}
    except (OSError, subprocess.CalledProcessError):
        names = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
                 if p.is_file() and not {".git", "__pycache__"} & set(p.parts)}
    return sorted(n for n in names if (ROOT / n).is_file())


def read(path):
    try:
        return path.read_text(encoding="utf-8-sig")
    except UnicodeDecodeError:
        return None  # binary


FILES = list_files()
TEXT = {f: t for f in FILES if (t := read(ROOT / f)) is not None}
KNOWN = set(FILES) | {p.as_posix() for f in FILES for p in Path(f).parents}
SKILLS = {f.split("/")[2]: f.rsplit("/", 1)[0] for f in FILES if re.fullmatch(r"skills/[^/]+/[^/]+/SKILL\.md", f)}
RULES = [f for f in TEXT if f.endswith(".md") and f.split("/")[0] in ("skills", "shared", "agents")]
DOCS = [f for f in TEXT if f.endswith(".md") and f not in RULES]


def unit(file):
    """The skill a file belongs to, else its top folder."""
    parts = file.split("/")
    return parts[2] if parts[0] == "skills" and len(parts) > 3 else parts[0]


def plain(text):
    return re.sub(r"[`*]", "", text).strip()


def sections(file, fenced=False):
    """Headings and bold lead-ins of a file; those inside code blocks only on request."""
    found, fence = [], None
    for line in TEXT[file].splitlines():
        mark = re.match(r"\s*(`{3,}|~{3,})", line)
        if mark and (fence is None or line.strip().startswith(fence) and not line.strip().strip("`~")):
            fence = mark[1] if fence is None else None
        elif fence is None or fenced:
            m = re.match(r"\s*#{1,6} (.+)", line) or re.match(r"\s*(?:[-*] |\d+\. )?\*\*(.+?)\*\*", line)
            if m:
                found.append(plain(m[1]).rstrip(".:"))
    return found


def installed(path):
    """An installed path (~/.claude/...) as a path in the repository; None if it is not ours."""
    m = re.match(r"~/\.claude/(dpr|skills|agents)/([^/]+)(?:/(.*))?$", path)
    if not m or m[1] == "dpr" and m[2] in USER_FILES or m[1] == "skills" and m[2].startswith("openspec-"):
        return None
    base = {"dpr": m[2], "skills": SKILLS.get(m[2], f"skills/?/{m[2]}"),
            "agents": "agents" if m[2] == "dpr" else f"agents/?/{m[2]}"}[m[1]]
    return f"{base}/{m[3] or ''}".rstrip("/")


def resolve(path, file):
    """The repository file a path named in `file` means, or None."""
    if path.startswith("~"):
        candidates = [installed(path)]
    else:
        here = file.rsplit("/", 1)[0]
        candidates = [f"{here}/{path}"]
        if file.startswith("skills/"):
            root = SKILLS.get(unit(file), here)
            candidates += [f"{root}/{path}", f"{root}/references/{path}", f"{root}/phases/{path}"]
        candidates += [f"shared/{path}", f"shared/flow/{path}"]
        candidates += [path] if path in ROOT_FILES else []
    return next((c for c in candidates if c and os.path.normpath(c).replace("\\", "/") in KNOWN), None)


def is_pattern(path):
    return re.search(r"[<>*{}]|\.\.\.", path) is not None


def check_paths():
    for file in RULES + DOCS:
        for no, line in enumerate(TEXT[file].splitlines(), 1):
            where, seen = f"{file}:{no}", set()
            # Installed paths, anywhere in the text: also in commands and code blocks.
            for m in re.finditer(r"~/\.claude/(?:dpr|agents|skills)/[^\s`\"'),;]*", line):
                path = m[0].rstrip(".:/")
                target = installed(path)
                seen.add(path)
                if target and not is_pattern(path) and target not in KNOWN:
                    error("paths", where, f"{path} does not exist")
            for m in re.finditer(r"\]\(([^)\s#]*)(?:#([^)\s]+))?\)", line):
                check_link(where, file, m[1], m[2])
            if file in DOCS:
                continue  # docs name files of other projects and planned ones freely
            for path in re.findall(rf"`({PATH}|(?:references|phases|scripts|flow)/[^`\s]*)`", line):
                if path in seen or is_pattern(path) or path in PROJECT_FILES:
                    continue
                if not resolve(path.rstrip("/"), file):
                    error("paths", where, f"{path} does not exist")


def slug(heading):
    return re.sub(r"[^\w\- ]", "", heading.lower()).replace(" ", "-")


def check_link(where, file, path, anchor):
    if re.match(r"[a-z]+:", path) or is_pattern(path) or file in RULES and path in PROJECT_FILES:
        return
    target = os.path.normpath(os.path.join(os.path.dirname(file), path)).replace("\\", "/") if path else file
    if target not in KNOWN:
        error("paths", where, f"link to {path}, which does not exist")
    elif anchor and target in TEXT and anchor not in map(slug, sections(target)):
        error("sections", where, f"{target} has no section #{anchor}")


def match_section(text, names):
    """The rest of the text after the section it starts with, or None if there is none."""
    m = re.match(r"`#+ ([^`]+)`(.*)", text) or re.match(r'"([^"]+)"(.*)', text)
    if m:
        return m[2] if plain(m[1]).rstrip(".:") in names else None
    m = re.match(r"block (\d+)\b(.*)", text)
    if m:
        return m[2] if any(n.startswith(m[1] + ". ") for n in names) else None
    text = plain(text)
    for name in sorted(names, key=len, reverse=True):
        for form in (name, re.sub(r"^\d+\. ", "", name)):
            if re.match(re.escape(form) + r"(?!\w)", text):
                return text[len(form):]
    return None


def check_sections():
    everywhere = {s for f in RULES + ["profile.example.md"] if f in TEXT for s in sections(f, fenced=True)}
    for file in RULES:
        named = []  # files named so far: what "The same file" can mean
        for no, line in enumerate(TEXT[file].splitlines(), 1):
            where = f"{file}:{no}"
            for m in re.finditer(rf"`({PATH})`(?: → (.+))?|[Tt]he same file → (.+)", line):
                path, text = m[1], m[2] or m[3]
                target = resolve(path, file) if path else None
                if target in TEXT:
                    named.append(target)
                if not text or path and (path in PROJECT_FILES and not target or target not in TEXT):
                    continue
                names = sections(target) if path else [s for f in named for s in sections(f)]
                label = target or "the same file"
                rest = match_section(text, names)
                if rest is None:
                    error("sections", where, f"{label} has no section: {text[:50]}")
                    continue
                more = re.match(r" and ([`\"A-Z].*)", rest)
                if more and match_section(more[1], names) is None:
                    error("sections", where, f"{label} has no section: {more[1][:50]}")
            for path, step in re.findall(rf"`({PATH})` steps? (\d+)", line):
                target = resolve(path, file)
                if target in TEXT and not any(n.startswith(step + ". ") for n in sections(target)):
                    error("sections", where, f"{target} has no step {step}")
            # A heading alone: a section of some skill, shared rule or artifact template, or of the profile.
            for m in re.finditer(r"(?<!→ )`#{2,6} ([^`]+)`", line):
                name = plain(m[1]).rstrip(".:")
                if is_pattern(name) or name in PROJECT_SECTIONS:
                    continue
                if not any(s == name or name.isdigit() and s.startswith(name + ". ") for s in everywhere):
                    error("sections", where, f'no skill, shared rule or template has the section "{name}"')


def check_personal():
    words, path = [], HOME / "denylist.txt"
    if path.is_file():
        words = [(no, w.strip()) for no, w in enumerate((read(path) or "").splitlines(), 1)
                 if w.strip() and not w.lstrip().startswith("#")]
    if not words:
        warnings.append(f"[personal] no words in {path}: project names are not checked")
    # An underscore ends a word, so "Name" is found in "Name_mobile_app".
    words = [(no, re.compile(rf"(?<![^\W_]){re.escape(w)}(?![^\W_])", re.I)) for no, w in words]
    email = re.compile(r"\b(?!git@|noreply@)[\w.+-]+@(?!example\.)[\w-]+(?:\.[\w-]+)*\.[A-Za-z]{2,}\b")
    home = re.compile(r"(?:\b[A-Za-z]:[\\/]+Users|(?<![\w.~])/(?:[a-z]/)?(?:Users|home))[\\/]+[\w.-]+", re.I)
    for file in FILES:
        lines = [(file, file)] + [(f"{file}:{no}", l) for no, l in enumerate(TEXT.get(file, "").splitlines(), 1)]
        for where, line in lines:
            if email.search(line):
                error("personal", where, "an e-mail address")
            if home.search(line):
                error("personal", where, "a path with a user name")
            if file == "LICENSE" and line.startswith("Copyright (c) "):
                continue  # a licence has to name its owner
            for no, word in words:  # the word itself is not printed: the output may be shared
                if word.search(line):
                    error("personal", where, f"the word on line {no} of the denylist")


def check_repeats():
    places = collections.defaultdict(list)
    for file in RULES:
        for no, line in enumerate(TEXT[file].splitlines(), 1):
            text = re.sub(r"[\W_]+", " ", line.lower()).strip()
            if len(text) >= MIN_REPEAT:
                places[text].append((unit(file), f"{file}:{no}"))
    known = {}
    for no, line in enumerate(TEXT.get(EXCEPTIONS, "").splitlines(), 1):
        if line.strip() and not line.startswith("#"):
            units, _, text = line.partition(" | ")
            known[text.strip()] = (no, set(units.split(", ")))
    for text, found in places.items():
        units = {u for u, _ in found}
        allowed = known.get(text, (0, set()))[1]
        if len(units) > 1 and not units <= allowed:
            error("repeats", found[0][1], f"also in {', '.join(w for _, w in found[1:])}: move it to shared/. "
                  f"As an exception: {', '.join(sorted(units))} | {text}")
    for text, (no, allowed) in known.items():
        units = {u for u, _ in places.get(text, [])}
        if len(units) < 2:
            error("repeats", f"{EXCEPTIONS}:{no}", "no longer repeated: delete the line")
        elif allowed - units:
            error("repeats", f"{EXCEPTIONS}:{no}", f"no longer in {', '.join(sorted(allowed - units))}: delete the name")


def check_size():
    for folder in SKILLS.values():
        file = f"{folder}/SKILL.md"
        lines, words = len(TEXT[file].splitlines()), len(TEXT[file].split())
        if lines > MAX_LINES or words > MAX_WORDS:
            error("size", file, f"{lines} lines, {words} words; the limit is {MAX_LINES} and {MAX_WORDS}: "
                  "move what one step needs to references/ or phases/")


def check_readme():
    rows = {m[1]: m[2] for m in re.finditer(r"^\| `/([\w-]+)` \| ([^|]+) \|", TEXT.get("README.md", ""), re.M)}
    for name in SKILLS:
        if name not in rows:
            error("readme", "README.md", f"/{name} is missing from the table of skills")
    for name, status in rows.items():
        if name not in SKILLS and status.strip() != "planned":
            error("readme", "README.md", f"/{name} is in the table, but there is no such skill")


def check_profile():
    path = HOME / "profile.md"
    if not path.is_file():
        warnings.append(f"[profile] no {path}: its headings are not compared")
        return
    def headings(text):
        return {l.rstrip(): no for no, l in enumerate((text or "").splitlines(), 1) if re.match(r"#+ ", l)}

    real, example = headings(read(path)), headings(TEXT.get("profile.example.md"))
    for heading in real.keys() - example.keys():  # not printed: a private heading may name a project
        error("profile", "profile.example.md", f"lacks the heading on line {real[heading]} of your profile")
    for heading in example.keys() - real.keys():
        error("profile", f"profile.example.md:{example[heading]}", f'"{heading}" is not in your profile')


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    for check in (check_paths, check_sections, check_personal, check_repeats, check_size, check_readme, check_profile):
        check()
    for line in warnings:
        print("warning:", line)
    for line in errors:
        print(line)
    print(f"{len(errors)} error(s)" if errors else f"OK: {len(SKILLS)} skills, {len(FILES)} files checked")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
