#!/usr/bin/env python3
"""Appends one finding about the dpr skills to the journal of the project, .dpr/journal.md.

The text comes on standard input, two paragraphs or lines: "What: <fact with its number>" and
"Fix: <proposed change and its place>". The script adds the number, the date and the commit of the
skills, and keeps .dpr/ out of git through .git/info/exclude, so no file of the project changes.
In a linked worktree the journal is the one of the main folder: it outlives the worktree.
The same finding of the same day, skill and phase is not written twice; on another day it is a repeat, which counts.
When REMIND entries wait for a review, it says so. /dpr-retro reads the journal with read_entries.

Usage: bash py.sh journal.py --skill <name> --phase <phase> --kind <kind> --by user|agent [--project <root>] <<'EOF'
       What: ...
       Fix: ...
       EOF
"""
import argparse, datetime, hashlib, json, os, re, subprocess, sys
from token_audit import skills_version

KINDS = ['error', 'extra-question', 'missed-question', 'overhead', 'manual-workaround', 'good-practice']
HEADER = '# Journal of findings about the dpr skills\n\nLocal, never committed. Written by the flows; read by /dpr-retro.\n'

RETRO = os.path.expanduser('~/.claude/dpr/retro.jsonl')  # the decisions of /dpr-retro
REMIND = 10
ENTRY = re.compile(r'^## (\d+) · (\S+) · (\S+) · (.+?) · (\S+)\n\n- What: (.*)\n- Fix: (.*)\n- Noticed by: (.*)\n- Skills: (.*)$', re.M)


def read_entries(path):
    """The entries of a journal. The key holds the name of the project's folder, so the same finding of two
    projects stays two, and not its path, so a moved project keeps its decisions."""
    project = os.path.basename(os.path.dirname(os.path.dirname(os.path.abspath(path))))
    with open(path, encoding='utf-8') as f:
        found = ENTRY.findall(f.read())
    names = ['number', 'date', 'skill', 'phase', 'kind', 'what', 'fix', 'by', 'skills']
    return [{**dict(zip(names, e)), 'key': hashlib.sha256('\n'.join((project, *e[:6])).encode('utf-8')).hexdigest()[:10]} for e in found]


def read_retro():
    if not os.path.exists(RETRO):
        return []
    with open(RETRO, encoding='utf-8') as f:
        return [json.loads(line) for line in f if line.strip()]


def git(project, *args):
    """Output of a git command, or None if it fails or there is no git."""
    try:
        res = subprocess.run(['git', '-C', project, *args], capture_output=True, check=True)
    except (OSError, subprocess.CalledProcessError):
        return None
    return res.stdout.decode('utf-8', 'replace').strip()


def find_root(project):
    """(folder of the journal, git folder or None)"""
    top, common = git(project, 'rev-parse', '--show-toplevel'), git(project, 'rev-parse', '--git-common-dir')
    if not top or not common:
        return os.path.abspath(project), None
    common = os.path.abspath(os.path.join(project, common))
    return (os.path.dirname(common) if os.path.basename(common) == '.git' else os.path.abspath(top)), common


def keep_out_of_git(root, common):
    """True if git ignores the journal."""
    ignored = lambda: git(root, 'check-ignore', '.dpr/journal.md') is not None
    if not ignored():
        path = os.path.join(common, 'info', 'exclude')
        os.makedirs(os.path.dirname(path), exist_ok=True)
        old = ''
        if os.path.exists(path):
            with open(path, encoding='utf-8', errors='surrogateescape') as f:
                old = f.read()
        with open(path, 'a', encoding='utf-8', newline='\n') as f:
            f.write(('\n' if old and not old.endswith('\n') else '') + '/.dpr/\n')
    return ignored()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--skill', required=True)
    ap.add_argument('--phase', required=True)
    ap.add_argument('--kind', required=True, choices=KINDS)
    ap.add_argument('--by', required=True, choices=['user', 'agent'], help='who noticed it')
    ap.add_argument('--project', default='.')
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')

    text = sys.stdin.buffer.read().decode('utf-8-sig')
    m = re.fullmatch(r'\s*What:(.+?)^\s*Fix:(.+)', text, re.S | re.M)
    what, fix = (' '.join(g.split()) for g in m.groups()) if m else ('', '')
    if not what or not fix:
        ap.error('standard input must hold "What: ..." and then "Fix: ..."')

    root, common = find_root(a.project)
    if common and not keep_out_of_git(root, common):
        print('Not written: git would still see .dpr/journal.md (is it tracked?)')
        return 1
    path = os.path.join(root, '.dpr', 'journal.md')
    old = HEADER
    if os.path.exists(path):
        with open(path, encoding='utf-8') as f:
            old = f.read()
    today = datetime.date.today().isoformat()
    if os.path.exists(path) and any((e['date'], e['skill'], e['phase'], e['what']) == (today, a.skill, a.phase, what)
                                    for e in read_entries(path)):
        print(f'Already in {path}')
        return 0
    number = max([int(n) for n in re.findall(r'^## (\d+) ', old, re.M)], default=0) + 1
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(f'{old.rstrip()}\n\n## {number} · {today} · {a.skill} · {a.phase} · {a.kind}\n\n'
                f'- What: {what}\n- Fix: {fix}\n- Noticed by: {a.by}\n- Skills: {skills_version() or "unknown"}\n')
    print(f'Entry {number} written to {path}')
    seen = {r.get('key') for r in read_retro()}
    waiting = sum(e['key'] not in seen for e in read_entries(path))
    if waiting >= REMIND:
        print(f'{waiting} entries wait for a review: tell the user to run /dpr-retro {path} in the repository of the skills')
    return 0


if __name__ == '__main__':
    sys.exit(main())
