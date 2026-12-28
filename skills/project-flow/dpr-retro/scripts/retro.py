#!/usr/bin/env python3
"""The bookkeeping of /dpr-retro: which journal entries are settled, what was accepted, and whether it helped.

Run it inside the repository of the skills. Decisions are kept in ~/.claude/dpr/retro.jsonl, one JSON object
per line; journals are only read. Free text (a reason, a title) comes on standard input.

  read [<journal or project folder> ...]   new entries in full, then what earlier reviews left; without
                                           arguments, the journals of earlier reviews
  decide <key> ... --as waiting|declined|elsewhere|kept|repeat [--of <id>] [--journal <path> ...]
                                           stdin: the reason. repeat: the finding of the accepted change --of came again
  numbers --metric <m> [--flow <f>] [--size <s>]
                                           the last logged changes: how many, average, lowest and highest
  next-id <A|B>                            the next number of a backlog item; numbers are never used twice
  accept <key> ... --id <id> --metric repeat|<m> [--target <x>] [--after <n>] [--flow <f>] [--size <s>] [--journal ...]
                                           stdin: the change in one line. Its row must be in docs/backlog.md already
  verdicts                                 every accepted change without a verdict: early, helped, failed
  close <id> --as helped|failed|dropped    stdin: the reason

Metrics: usd, review_findings, review_serious, user_remarks, late_questions, later_fixes, and part:<name>, the
dollars of one part of the log ("part:Grill"). All are better when lower: the average after the change must not
exceed --target. `repeat` is met when the finding does not come back. Both wait for --after logged changes.

A change is in force from the commit that removed its row from docs/backlog.md on develop; a logged change
or an entry counts as "after" if its version of the skills contains that commit.

Usage: bash py.sh retro.py <command> ...
"""
import argparse, datetime, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, os.path.join(HERE, *['..'] * 4, 'shared', 'scripts'))
from journal import RETRO, git, read_entries, read_retro  # noqa: E402
from token_audit import FLOWS, QUALITY, read_log  # noqa: E402

BACKLOG = 'docs/backlog.md'
METRICS = ['usd', *QUALITY, 'later_fixes']
BEFORE = 10  # logged changes an average "before" is taken from


def repository():
    root = git('.', 'rev-parse', '--show-toplevel')
    if not root or not all(os.path.exists(os.path.join(root, f)) for f in (BACKLOG, 'shared/scripts/journal.py')):
        sys.exit('Not the repository of the skills: run this in your clone of it.')
    if os.path.realpath(root) == os.path.realpath(os.path.expanduser('~/.claude/dpr/repo')):
        sys.exit('This is the installed copy, which is never edited: run this in your own clone.')
    return root


def write_retro(rows):
    os.makedirs(os.path.dirname(RETRO), exist_ok=True)
    with open(RETRO + '.tmp', 'w', encoding='utf-8', newline='\n') as f:
        f.writelines(json.dumps(r, ensure_ascii=False) + '\n' for r in rows)
    os.replace(RETRO + '.tmp', RETRO)


def note():
    text = ' '.join(sys.stdin.buffer.read().decode('utf-8-sig').split())
    if not text:
        sys.exit('The text on standard input is empty.')
    return text


def load(paths, rows):
    """key -> entry, of the journals named and those of earlier reviews."""
    named = []
    for p in paths:
        p = os.path.join(p, '.dpr', 'journal.md') if os.path.isdir(p) else p
        if not os.path.isfile(p):
            sys.exit(f'No journal: {p}')
        named.append(os.path.abspath(p))
    found = {}
    for p in dict.fromkeys(named + [r['journal'] for r in rows if r.get('journal')]):
        if not os.path.isfile(p):
            print(f'Journal of an earlier review not found: {p}')
            continue
        entries = read_entries(p)
        if p in named and not entries:
            sys.exit(f'No entries in {p}')
        for e in entries:
            found[e['key']] = {**e, 'journal': p, 'project': os.path.basename(os.path.dirname(os.path.dirname(p)))}
    return found


def show(e):
    print(f"\n[{e['key']}] {e['project']} #{e['number']} · {e['date']} · {e['skill']} · {e['phase']} · {e['kind']}"
          f" · by {e['by']} · skills {e['skills']}\n  What: {e['what']}\n  Fix: {e['fix']}")


def read(a, rows, root):
    entries, seen = load(a.journals, rows), {r['key'] for r in rows if 'key' in r}
    new = [e for k, e in entries.items() if k not in seen]
    print(f'## New entries: {len(new)}')
    for e in new:
        show(e)
    for state, title in (('waiting', 'Waiting for a repeat'), ('kept', 'Good practice to keep'), ('declined', 'Declined')):
        old = [r for r in rows if r.get('state') == state]
        print(f'\n## {title}: {len(old)}')
        for r in old:
            print(f"[{r['key']}] {r['project']} · {r['skill']} · {r['kind']} · {r['what']} → {r['note']}")
    changes = [r for r in rows if 'id' in r]
    print(f'\n## Accepted changes: {len(changes)}')
    for r in changes:
        print(f"{r['id']} · {r['verdict'] or 'open'} · {r['note']}" + (f" → {r['why']}" if r.get('why') else ''))


def settle(a, rows, state, text, of=None):
    """Rows with the entries `a.keys` set to the state; a later decision replaces an earlier one."""
    entries = load(a.journal, rows)
    old = {r['key']: r for r in rows if 'key' in r}
    result = [r for r in rows if r.get('key') not in a.keys]
    for key in dict.fromkeys(a.keys):
        e = entries.get(key) or old.get(key)
        if not e:
            sys.exit(f'No entry {key} in the journals; name its journal with --journal.')
        result.append({**{f: e[f] for f in ('key', 'journal', 'project', 'date', 'skill', 'kind', 'what', 'skills')},
                       'state': state, 'of': of, 'note': text, 'decided': datetime.date.today().isoformat()})
    return result


def decide(a, rows, root):
    if (a.state == 'repeat') != bool(a.of):
        sys.exit('--of goes with --as repeat, and only with it.')
    if a.of and not any(r.get('id') == a.of for r in rows):
        sys.exit(f'No accepted change {a.of}.')
    write_retro(settle(a, rows, a.state, note(), a.of))
    print(f'{len(set(a.keys))} recorded as {a.state}')


def metric(text):
    if text not in METRICS + ['repeat'] and not re.fullmatch(r'part:.+', text):
        raise argparse.ArgumentTypeError(f"one of repeat, {', '.join(METRICS)}, part:<name>")
    return text


def logged(m):
    """Logged changes of the flow and the size of a measure."""
    return [e for _, e in read_log() if e and (not m['flow'] or e.get('flow') == m['flow'])
            and (not m['size'] or e.get('size') == m['size'])]


def value(e, name):
    """A number of a logged change, or None if it is not known."""
    if name.startswith('part:'):
        return ((e.get('by_part') or {}).get(name[5:]) or {}).get('usd')
    return e.get(name)


def values(log, name):
    return [v for v in (value(e, name) for e in log) if v is not None]


def average(numbers):
    return round(sum(numbers) / len(numbers), 2) if numbers else None


def numbers(a, rows, root):
    v = values(logged(vars(a)), a.metric)[-BEFORE:]
    print(f'{a.metric}, flow {a.flow or "any"}, size {a.size or "any"}: ' +
          (f'{len(v)} changes, average {average(v)}, from {min(v)} to {max(v)}' if v else 'no logged change has this number'))


def next_id(a, rows, root):
    history = git(root, 'log', '--all', '-p', '--format=', '--', BACKLOG) or ''
    with open(os.path.join(root, BACKLOG), encoding='utf-8') as f:
        used = re.findall(rf'^[+-]?\| {a.section}(\d+) \|', history + '\n' + f.read(), re.M)
    used += [r['id'][1:] for r in rows if r.get('id', '').startswith(a.section)]
    print(f'{a.section}{max(map(int, used), default=0) + 1}')


def accept(a, rows, root):
    with open(os.path.join(root, BACKLOG), encoding='utf-8') as f:
        if f'| {a.id} |' not in f.read():
            sys.exit(f'{a.id} has no row in {BACKLOG}: write it first.')
    if any(r.get('id') == a.id for r in rows):
        sys.exit(f'{a.id} is taken by an earlier change.')
    if (a.metric == 'repeat') != (a.target is None):
        sys.exit('--target goes with every metric but repeat.')
    measure = {f: getattr(a, f) for f in ('metric', 'target', 'after', 'flow', 'size')}
    before = None if a.metric == 'repeat' else average(values(logged(measure), a.metric)[-BEFORE:])
    text = note()
    write_retro(settle(a, rows, 'accepted', text, a.id) + [{
        'id': a.id, 'note': text, 'entries': a.keys, 'measure': measure, 'before': before,
        'accepted': datetime.date.today().isoformat(), 'commit': None, 'verdict': None}])
    print(f'{a.id} accepted, before: {before if before is not None else "no number"}')


def in_force(root, item):
    """(commit that removed the item from the backlog on develop, or None; what is known instead)"""
    ref = next((r for r in ('origin/develop', 'develop') if git(root, 'rev-parse', '-q', '--verify', r)), 'HEAD')
    row = f'| {item} |'
    with open(os.path.join(root, BACKLOG), encoding='utf-8') as f:
        here = row in f.read()
    if row in (git(root, 'show', f'{ref}:{BACKLOG}') or ''):
        return None, 'not done yet' if here else 'done, not merged yet'
    commit = git(root, 'log', '-1', '--format=%H', f'-S{row}', ref, '--', BACKLOG)
    if commit:
        return commit, ''
    return None, 'not done yet' if here else f'not in the backlog and not in the history of {ref}: ask for its commit, then --commit {item}=<hash>'


def contains(root, version, commit):
    """Whether a version of the skills, as `git describe` gives it, has the commit; None if not known."""
    m = re.fullmatch(r'(?:.*-g)?([0-9a-f]{4,40})(?:-dirty)?', version or '')
    if not m:
        return None
    code = subprocess.run(['git', '-C', root, 'merge-base', '--is-ancestor', commit, m[1]], capture_output=True).returncode
    return {0: True, 1: False}.get(code)


def verdicts(a, rows, root):
    given = dict(c.split('=', 1) for c in a.commit)
    for item, commit in given.items():
        full = git(root, 'rev-parse', '-q', '--verify', commit + '^{commit}')
        change = next((r for r in rows if r.get('id') == item), None)
        if not full or not change:
            sys.exit(f'No accepted change {item} or no commit {commit}.')
        change['commit'] = full
    if given:
        write_retro(rows)
    changes = [r for r in rows if 'id' in r and not r['verdict']]
    if not changes:
        print('No accepted change waits for a verdict.')
    for r in changes:
        m = r['measure']
        scope = ' '.join(filter(None, [m['flow'], m['size']])) or 'any flow'
        goal = 'does not come back' if m['metric'] == 'repeat' else f"{m['metric']} ≤ {m['target']:g}, before {r['before']}"
        print(f"\n{r['id']} · {r['note']}\n  Measure: {goal}, over {m['after']} changes ({scope})")
        commit, state = (r['commit'], '') if r['commit'] else in_force(root, r['id'])
        again = [e for e in rows if e.get('state') == 'repeat' and e['of'] == r['id']]
        if not commit:
            print(f'  Verdict: {state}' + (f'; the finding came again {len(again)} times' if again else ''))
            continue
        log = logged(m)
        after = [e for e in log if contains(root, e.get('skills'), commit)]
        unknown = sum(contains(root, e.get('skills'), commit) is None for e in log if e.get('date', '') >= r['accepted'])
        back = [e for e in again if contains(root, e['skills'], commit)]
        print(f"  In force from {commit[:7]}, {len(after)} changes since" + (f', {unknown} of an unknown version' if unknown else ''))
        if back:
            print('  Came back: ' + ', '.join(f"[{e['key']}] {e['project']}" for e in back))
        if m['metric'] == 'repeat':
            verdict = 'failed' if back else 'helped' if len(after) >= m['after'] else 'early'
        else:
            v = values(after, m['metric'])
            print(f"  Now: {average(v) if v else 'no number'} ({len(v)} changes with the number)")
            verdict = 'early' if len(v) < m['after'] else 'helped' if sum(v) / len(v) <= m['target'] else 'failed'
        print(f'  Verdict: {verdict}')
        for name in ('usd', *QUALITY):  # for reference: a gain here must not be paid for there
            v = values(after, name)
            if v:
                old = values([e for e in log if contains(root, e.get('skills'), commit) is False], name)
                print(f'    {name}: {average(old[-BEFORE:]) if old else "?"} → {average(v)}')


def close(a, rows, root):
    change = next((r for r in rows if r.get('id') == a.id), None)
    if not change:
        sys.exit(f'No accepted change {a.id}.')
    change.update(verdict=a.state, why=note(), closed=datetime.date.today().isoformat())
    write_retro(rows)
    print(f'{a.id}: {a.state}')


def positive(text):
    if int(text) < 1:
        raise ValueError
    return int(text)


def main():
    ap = argparse.ArgumentParser(description='Bookkeeping of /dpr-retro; see the header of the file.')
    sub = ap.add_subparsers(dest='command', required=True)

    def command(name, run):
        p = sub.add_parser(name)
        p.set_defaults(run=run)
        return p

    def scope(p):
        p.add_argument('--flow', choices=list(FLOWS))
        p.add_argument('--size', choices=['S', 'M', 'L'])

    command('read', read).add_argument('journals', nargs='*')
    p = command('decide', decide)
    p.add_argument('keys', nargs='+')
    p.add_argument('--as', dest='state', required=True, choices=['waiting', 'declined', 'elsewhere', 'kept', 'repeat'])
    p.add_argument('--of')
    p.add_argument('--journal', action='append', default=[])
    p = command('numbers', numbers)
    p.add_argument('--metric', required=True, type=metric)
    scope(p)
    command('next-id', next_id).add_argument('section', choices=['A', 'B'])
    p = command('accept', accept)
    p.add_argument('keys', nargs='+')
    p.add_argument('--id', required=True)
    p.add_argument('--metric', required=True, type=metric)
    p.add_argument('--target', type=float)
    p.add_argument('--after', type=positive, default=5)
    p.add_argument('--journal', action='append', default=[])
    scope(p)
    command('verdicts', verdicts).add_argument('--commit', action='append', default=[], metavar='<id>=<hash>')
    p = command('close', close)
    p.add_argument('id')
    p.add_argument('--as', dest='state', required=True, choices=['helped', 'failed', 'dropped'])
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    sys.stderr.reconfigure(encoding='utf-8')
    a.run(a, read_retro(), repository())
    return 0


if __name__ == '__main__':
    sys.exit(main())
