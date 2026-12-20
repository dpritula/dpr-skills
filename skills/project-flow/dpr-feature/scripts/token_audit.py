#!/usr/bin/env python3
"""Token and cost audit of one dpr-feature change.

Reads the local Claude Code transcripts of the project, finds the sessions of the
change (titles "Propose: <name>", "Apply: <name>", "Finish: <name>", any title that
contains <name>, and the grill session the propose session was launched from) and
prints a Markdown table: phase, model, calls, API-equivalent USD, share.

Usage: python token_audit.py <change-name> [--project <repo root>] [--base <git ref>]
       [--sessions <id> <id> ...]

Prices are list prices per million tokens (input, 5m cache write, 1h cache write,
cache read, output); they match the totalCostUSD Claude Code records itself.
"""
import argparse, collections, glob, json, os, re, subprocess, sys

PRICES = {
    'opus': (4, 5, 8, 0.2, 20),
    'sonnet': (2, 2.5, 4, 0.1, 10),
    'haiku': (1, 1.25, 2, 0.1, 5),
}


def price(model):
    for k, v in PRICES.items():
        if k in (model or ''):
            return k, v
    return None, None


def transcript_dir(project):
    key = re.sub(r'[:\\/]', '-', os.path.abspath(project))
    return os.path.join(os.path.expanduser('~/.claude/projects'), key)


def read_jsonl(path):
    with open(path, encoding='utf-8') as f:
        for line in f:
            try:
                yield json.loads(line)
            except ValueError:
                continue


def session_meta(base):
    """sid -> (title, [parent sids], first timestamp)"""
    meta = {}
    for f in glob.glob(os.path.join(base, '*.jsonl')):
        sid = os.path.basename(f)[:-6]
        title, parents, first = '', [], None
        try:
            with open(os.path.join(base, sid, 'custom-title.json'), encoding='utf-8') as t:
                title = json.load(t).get('customTitle', '')
        except (OSError, ValueError):
            pass
        for d in read_jsonl(f):
            if d.get('type') == 'derived-from':
                parents = [s.get('id') for s in d.get('sessions') or [] if s.get('id')]
            if not first and d.get('timestamp'):
                first = d['timestamp']
        meta[sid] = (title, parents, first or '')
    return meta


def find_sessions(meta, name):
    low = name.lower()
    picked = {sid for sid, (t, _, _) in meta.items() if low in t.lower()}
    for sid, (t, parents, _) in meta.items():
        if t.lower().startswith('propose:') and low in t.lower():
            picked.update(p for p in parents if p in meta)  # the grill session
    return picked


def phase_of(title, name):
    t = title.lower()
    for p in ('propose', 'apply', 'finish'):
        if t.startswith(p + ':'):
            return p.capitalize()
    return 'Grill'


def sub_kind(meta_path):
    try:
        with open(meta_path, encoding='utf-8') as f:
            m = json.load(f)
    except (OSError, ValueError):
        return 'subagent'
    if m.get('spawnDepth', 1) > 1:
        return 'review, nested'
    d = (m.get('description') or '').lower()
    if re.match(r'group \d', d):
        return 'groups'
    if 'review' in d and not d.startswith('fix'):
        return 'review'
    if m.get('agentType') == 'Explore':
        return 'explore'
    return 'fixes'


def costs(path, seen):
    out = collections.defaultdict(lambda: [0, 0.0])  # model -> [calls, usd]
    for d in read_jsonl(path):
        if d.get('type') != 'assistant':
            continue
        m = d.get('message') or {}
        u = m.get('usage')
        key = m.get('id') or d.get('requestId')
        fam, p = price(m.get('model'))
        if not u or not p or key in seen:
            continue
        seen.add(key)
        cc = u.get('cache_creation') or {}
        w5 = cc.get('ephemeral_5m_input_tokens', 0)
        w1 = u.get('cache_creation_input_tokens', 0) - w5
        usd = (u.get('input_tokens', 0) * p[0] + w5 * p[1] + w1 * p[2]
               + u.get('cache_read_input_tokens', 0) * p[3] + u.get('output_tokens', 0) * p[4]) / 1e6
        out[fam][0] += 1
        out[fam][1] += usd
    return out


def ts_lines(project, base):
    try:
        res = subprocess.run(['git', '-C', project, 'diff', '--numstat', base],
                             capture_output=True, text=True, check=True).stdout
        unt = subprocess.run(['git', '-C', project, 'ls-files', '--others', '--exclude-standard'],
                             capture_output=True, text=True, check=True).stdout.split()
    except (OSError, subprocess.CalledProcessError):
        return None
    code = tests = 0
    rows = [l.split('\t') for l in res.splitlines() if l.count('\t') == 2]
    for f in unt:
        try:
            with open(os.path.join(project, f), encoding='utf-8', errors='ignore') as h:
                rows.append([str(sum(1 for _ in h)), '0', f])
        except OSError:
            pass
    for added, _, f in rows:
        if not re.search(r'\.(ts|tsx|css|sql)$', f) or re.search(r'fixture|golden|snap', f) or added == '-':
            continue
        code += int(added)
        if re.search(r'\.test\.|\.spec\.|/e2e/', f):
            tests += int(added)
    return code, tests


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('name')
    ap.add_argument('--project', default='.')
    ap.add_argument('--base', help='git ref to count changed TypeScript lines against, e.g. origin/develop')
    ap.add_argument('--sessions', nargs='*', help='session ids (prefixes) instead of the title search')
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

    base = transcript_dir(a.project)
    meta = session_meta(base)
    if a.sessions:
        sids = {s for s in meta if any(s.startswith(x) for x in a.sessions)}
    else:
        sids = find_sessions(meta, a.name)
    if not sids:
        print(f'No sessions found for "{a.name}" in {base}')
        return 1

    order = ['Grill', 'Propose', 'Apply', 'Finish']
    rows = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0.0]))
    seen = set()
    for sid in sorted(sids, key=lambda s: meta[s][2]):
        ph = phase_of(meta[sid][0], a.name)
        for fam, (n, usd) in costs(os.path.join(base, sid + '.jsonl'), seen).items():
            label = f'{ph}: conductor' if ph == 'Apply' else ph
            rows[(order.index(ph), label)][fam][0] += n
            rows[(order.index(ph), label)][fam][1] += usd
        for sf in sorted(glob.glob(os.path.join(base, sid, 'subagents', '*.jsonl'))):
            kind = sub_kind(sf[:-6] + '.meta.json')
            label = f'{ph}: {kind}' if ph == 'Apply' else f'{ph}: subagents'
            for fam, (n, usd) in costs(sf, seen).items():
                rows[(order.index(ph), label)][fam][0] += n
                rows[(order.index(ph), label)][fam][1] += usd

    total = sum(v[1] for r in rows.values() for v in r.values())
    by_model = collections.Counter()
    print(f'### Token audit: {a.name}\n')
    print('| Phase | Model | Calls | USD | Share |\n|---|---|---|---|---|')
    for (_, label), fams in sorted(rows.items()):
        for fam, (n, usd) in sorted(fams.items(), key=lambda x: -x[1][1]):
            by_model[fam] += usd
            print(f'| {label} | {fam} | {n} | {usd:.2f} | {usd / total * 100:.0f}% |')
    print(f'| **Total** | | | **{total:.2f}** | |\n')
    print('By model: ' + ', '.join(f'{k} ${v:.2f} ({v / total * 100:.0f}%)' for k, v in by_model.most_common()))
    if a.base:
        lines = ts_lines(a.project, a.base)
        if lines and lines[0]:
            print(f'Changed TypeScript lines vs {a.base}: {lines[0]} ({lines[1]} in tests); '
                  f'${total / lines[0] * 1000:.2f} per 1K lines')
    print('Sessions: ' + ', '.join(f'{meta[s][0] or s[:8]} ({s[:8]})' for s in sorted(sids, key=lambda s: meta[s][2])))
    print('\nUSD are API-equivalent list prices, a proxy for the subscription limit.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
