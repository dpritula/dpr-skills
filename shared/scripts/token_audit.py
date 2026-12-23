#!/usr/bin/env python3
"""Token and cost audit of one change made with a dpr skill (a feature or a fix).

Reads the local Claude Code transcripts of the project, finds the sessions of the
change (titles "<Phase>: <name>", any title that contains <name>, and the first
session the later ones were launched from) and prints a Markdown table: phase, model,
calls, API-equivalent USD, share; then the signals for the insights block: context
size and cache rebuilds per part, the largest tool results and repeated reads.

Usage: python token_audit.py <change-name> [--flow feature|fix] [--project <root>]
       [--base <git ref>] [--current] [--sessions <id> <id> ...]
       [--log --size S|M|L]

--current adds the session the script runs in, whatever its title (a change done in
one session has no "<Phase>: <name>" title). --log records the result as one line of
~/.claude/dpr/token-log.jsonl; a re-run for the same change replaces its line.

Prices are list prices per million tokens (input, 5m cache write, 1h cache write,
cache read, output); they match the totalCostUSD Claude Code records itself.
"""
import argparse, collections, datetime, glob, json, os, re, subprocess, sys

# The phases of each flow, in order. The first one has no title of its own: it is the
# session the user started. 'detail' phases show their subagents split by kind.
FLOWS = {
    'feature': {'phases': ['Grill', 'Propose', 'Apply', 'Finish'], 'detail': {'Apply'}},
    'fix': {'phases': ['Diagnose', 'Propose', 'Fix', 'Finish'], 'detail': {'Fix'}},
}
SINGLE = 'Single session'  # the whole change ran in one session
LOG = os.path.expanduser('~/.claude/dpr/token-log.jsonl')
CODE = (r'\.(ts|tsx|js|jsx|mjs|cjs|vue|svelte|css|scss|html|sql|py|cs|fs|java|kt|kts|swift|go|rs|rb|php'
        r'|c|h|cc|cpp|hpp|m|mm|dart|ex|exs|scala|lua|sh|ps1)$')
TESTS = r'\.test\.|\.spec\.|_test\.|(^|/)test_|Tests?\.\w+$|(^|/)(e2e|tests?|__tests__)/'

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
    key = re.sub(r'[^A-Za-z0-9]', '-', os.path.abspath(project))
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


def norm(text):
    return re.sub(r'[-_\s]+', ' ', text.lower())


def find_sessions(meta, name, phases):
    low = norm(name)  # "report-indicator-overlays" also matches the title "Report indicator overlays"
    picked = {sid for sid, (t, _, _) in meta.items() if low in norm(t)}
    for sid, (t, parents, _) in meta.items():
        if phase_of(t, phases) != phases[0] and low in norm(t):
            picked.update(p for p in parents if p in meta)  # the first session
    return picked


def phase_of(title, phases):
    for p in phases[1:]:
        if title.lower().startswith(p.lower() + ':'):
            return p
    return phases[0]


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
    if d.startswith('implement'):
        return 'implementation'
    if 'review' in d and not d.startswith('fix'):
        return 'review'
    if m.get('agentType') == 'Explore':
        return 'explore'
    return 'fixes'


class Part:
    """Signals of one table row (phase part), summed over its transcripts."""

    def __init__(self):
        self.calls = self.ctx = self.peak = self.out = self.rebuilds = 0
        self.usd = self.write_usd = 0.0


def brief(name, inp, project):
    """A short label of a tool call: the file, the command or the pattern."""
    if name == 'Read':
        arg = inp.get('file_path', '') + (f":{inp['offset']}" if inp.get('offset') else '')
    elif name in ('Bash', 'PowerShell'):
        arg = inp.get('command', '')
    elif name == 'Grep':
        arg = f"{inp.get('pattern', '')} in {inp.get('path', '.')}"
    elif name in ('Agent', 'Task'):
        arg = inp.get('description', '')
    else:
        arg = next((v for v in inp.values() if isinstance(v, str)), '')
    root = os.path.abspath(project)
    for r in (root, root.replace('\\', '/')):
        arg = arg.replace(r + os.sep, '').replace(r + '/', '')
    arg = ' '.join(arg.split())
    return f'{name} {arg[:80]}'.strip()


def text_len(content):
    if isinstance(content, str):
        return len(content)
    return sum(len(c.get('text', '')) for c in content or [] if isinstance(c, dict))


def costs(path, seen, part, sig, label, project):
    out = collections.defaultdict(lambda: [0, 0.0])  # model -> [calls, usd]
    uses, reads, first = {}, collections.Counter(), True
    for d in read_jsonl(path):
        m = d.get('message') or {}
        if d.get('type') == 'user' and isinstance(m.get('content'), list):
            for c in m['content']:
                if isinstance(c, dict) and c.get('type') == 'tool_result' and c.get('tool_use_id') not in sig['results_seen']:
                    sig['results_seen'].add(c.get('tool_use_id'))
                    sig['results'].append((text_len(c.get('content')), uses.get(c.get('tool_use_id'), '?'), label))
            continue
        if d.get('type') != 'assistant':
            continue
        for c in m.get('content') or []:
            if isinstance(c, dict) and c.get('type') == 'tool_use' and c.get('id') not in uses:
                uses[c.get('id')] = brief(c.get('name'), c.get('input') or {}, project)
                if c.get('name') == 'Read':
                    reads[uses[c.get('id')]] += 1
        u = m.get('usage')
        key = m.get('id') or d.get('requestId')
        fam, p = price(m.get('model'))
        if not u or not p or key in seen:
            continue
        seen.add(key)
        cc = u.get('cache_creation') or {}
        w5 = cc.get('ephemeral_5m_input_tokens', 0)
        wr = u.get('cache_creation_input_tokens', 0)
        rd = u.get('cache_read_input_tokens', 0)
        w1 = wr - w5
        write_usd = (w5 * p[1] + w1 * p[2]) / 1e6
        usd = (u.get('input_tokens', 0) * p[0] + rd * p[3] + u.get('output_tokens', 0) * p[4]) / 1e6 + write_usd
        out[fam][0] += 1
        out[fam][1] += usd
        ctx = u.get('input_tokens', 0) + wr + rd
        part.calls += 1
        part.ctx += ctx
        part.peak = max(part.peak, ctx)
        part.out += u.get('output_tokens', 0)
        part.usd += usd
        part.write_usd += write_usd
        if not first and wr > 20000 and wr > rd:
            part.rebuilds += 1  # the cache expired or the context was rebuilt
        first = False
    sig['rereads'] += [(n, arg, label) for arg, n in reads.items() if n > 1]
    return out


def print_signals(parts, sig):
    k = lambda n: f'{n / 1000:.0f}K'
    print('\n#### Signals for the insights\n')
    print('| Part | Calls | Avg context | Peak context | Cache writes | Output | Rebuilds |\n|---|---|---|---|---|---|---|')
    for (_, label), p in sorted(parts.items()):
        if p.calls:
            print(f'| {label} | {p.calls} | {k(p.ctx / p.calls)} | {k(p.peak)} | '
                  f'{p.write_usd / p.usd * 100 if p.usd else 0:.0f}% of cost | {k(p.out)} | {p.rebuilds} |')
    groups = collections.defaultdict(lambda: [0, 0, set()])  # call -> [chars, count, parts]
    for n, arg, label in sig['results']:
        key = re.sub(r'^(Bash|PowerShell) (cd \S+ (&&|;) )?', 'shell: ', arg)
        key = re.sub(r'^(Read .*?):\d+$', r'\1', key)[:60]
        groups[key][0] += n
        groups[key][1] += 1
        groups[key][2].add(label)
    big = sorted(groups.items(), key=lambda g: -g[1][0])[:8]
    if big:
        print('\nHeaviest tool results, same call summed (about chars/4 tokens; '
              'each stays in its context and is re-read on every later call):')
        for key, (n, cnt, labels) in big:
            print(f'- {n / 4000:.1f}K  {cnt}x  {key}  ({", ".join(sorted(labels))})')
    rr = sorted(sig['rereads'], key=lambda r: -r[0])[:5]
    if rr:
        print('\nRepeated reads of the same file and offset:')
        for n, arg, label in rr:
            print(f'- {n}x  {arg}  ({label})')


def code_lines(project, base):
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
        if not re.search(CODE, f) or re.search(r'fixture|golden|snap', f) or added == '-':
            continue
        code += int(added)
        if re.search(TESTS, f):
            tests += int(added)
    return code, tests


def write_log(entry):
    """One JSON line per change; the line of an earlier run for the same change is replaced."""
    key = lambda e: (e.get('project'), e.get('flow'), e.get('name'))
    kept = []
    if os.path.exists(LOG):
        with open(LOG, encoding='utf-8') as f:
            for line in f:
                try:
                    if key(json.loads(line)) == key(entry):
                        continue
                except (ValueError, AttributeError):
                    pass  # not ours to drop
                if line.strip():
                    kept.append(line.rstrip('\n'))
    kept.append(json.dumps(entry, ensure_ascii=False))
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    tmp = LOG + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        f.write('\n'.join(kept) + '\n')
    os.replace(tmp, LOG)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('name')
    ap.add_argument('--project', default='.')
    ap.add_argument('--base', help='git ref to count changed code lines against, e.g. develop')
    ap.add_argument('--flow', choices=sorted(FLOWS), default='feature')
    ap.add_argument('--current', action='store_true', help='include the session this runs in')
    ap.add_argument('--log', action='store_true', help='record the result in ' + LOG)
    ap.add_argument('--size', choices=['S', 'M', 'L'], help='size of the change, for the log')
    ap.add_argument('--sessions', nargs='*', help='session ids (prefixes) instead of the title search')
    a = ap.parse_args()
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except AttributeError:
        pass

    flow = FLOWS[a.flow]
    phases = flow['phases']
    base = transcript_dir(a.project)
    meta = session_meta(base)
    if a.sessions:
        sids = {s for s in meta if any(s.startswith(x) for x in a.sessions)}
    else:
        sids = find_sessions(meta, a.name, phases)
    if a.current:
        cur = os.environ.get('CLAUDE_CODE_SESSION_ID')
        if cur in meta:
            sids.add(cur)
        else:
            print(f'Current session not found in {base}: the table may be incomplete.\n')
    if not sids:
        print(f'No sessions found for "{a.name}" in {base}')
        return 1

    single = len(sids) == 1 and phase_of(meta[min(sids)][0], phases) == phases[0]
    order = [SINGLE] if single else phases
    detail = {SINGLE} if single else flow['detail']
    rows = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0.0]))
    seen = set()
    parts = collections.defaultdict(Part)
    sig = {'results': [], 'results_seen': set(), 'rereads': []}
    for sid in sorted(sids, key=lambda s: meta[s][2]):
        ph = SINGLE if single else phase_of(meta[sid][0], phases)
        label = f'{ph}: conductor' if ph == 'Apply' else f'{ph}: main' if ph in detail else ph
        part = parts[(order.index(ph), label)]
        for fam, (n, usd) in costs(os.path.join(base, sid + '.jsonl'), seen, part, sig, label, a.project).items():
            rows[(order.index(ph), label)][fam][0] += n
            rows[(order.index(ph), label)][fam][1] += usd
        for sf in sorted(glob.glob(os.path.join(base, sid, 'subagents', '*.jsonl'))):
            kind = sub_kind(sf[:-6] + '.meta.json')
            label = f'{ph}: {kind}' if ph in detail else f'{ph}: subagents'
            part = parts[(order.index(ph), label)]
            for fam, (n, usd) in costs(sf, seen, part, sig, label, a.project).items():
                rows[(order.index(ph), label)][fam][0] += n
                rows[(order.index(ph), label)][fam][1] += usd

    total = sum(v[1] for r in rows.values() for v in r.values())
    by_model = collections.Counter()
    print(f'### Token audit: {a.name}\n')
    print('| Phase | Model | Calls | USD | Share |\n|---|---|---|---|---|')
    for (_, label), fams in sorted(rows.items()):
        for fam, (n, usd) in sorted(fams.items(), key=lambda x: -x[1][1]):
            by_model[fam] += usd
            print(f'| {label} | {fam} | {n} | {usd:.2f} | {usd / (total or 1) * 100:.0f}% |')
    print(f'| **Total** | | | **{total:.2f}** | |\n')
    print('By model: ' + ', '.join(f'{k} ${v:.2f} ({v / (total or 1) * 100:.0f}%)' for k, v in by_model.most_common()))
    lines = code_lines(a.project, a.base) if a.base else None
    if lines and lines[0]:
        # A fix is judged by its total: a two-line fix makes the cost per line meaningless.
        per = f'; ${total / lines[0] * 1000:.2f} per 1K lines' if a.flow == 'feature' else ''
        print(f'Changed code lines vs {a.base}: {lines[0]} ({lines[1]} in tests){per}')
    print('Sessions: ' + ', '.join(f'{meta[s][0] or s[:8]} ({s[:8]})' for s in sorted(sids, key=lambda s: meta[s][2])))
    print('\nUSD are API-equivalent list prices, a proxy for the subscription limit.')
    print_signals(parts, sig)
    if a.log:
        write_log({
            'date': datetime.date.today().isoformat(), 'project': os.path.basename(os.path.abspath(a.project)),
            'flow': a.flow, 'name': a.name, 'size': a.size, 'usd': round(total, 2),
            'by_model': {k: round(v, 2) for k, v in by_model.most_common()},
            'by_part': {label: {'usd': round(p.usd, 2), 'calls': p.calls, 'avg_context': round(p.ctx / p.calls),
                                'peak_context': p.peak, 'rebuilds': p.rebuilds}
                        for (_, label), p in sorted(parts.items()) if p.calls},
            'code_lines': lines[0] if lines else None, 'test_lines': lines[1] if lines else None,
            'sessions': len(sids)})
        print(f'\nRecorded in {LOG}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
