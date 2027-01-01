#!/usr/bin/env python3
"""Token and cost audit of one change made with a dpr skill (a feature, a fix, a chore, a spike or a project's bootstrap).

Reads the local Claude Code transcripts of the project, finds the sessions of the
change (titles "<name>: <Label>" as in shared/session-names.md, any title that contains <name>, and the first
session the later ones were launched from) and prints Markdown: the cost by phase and
model, then the signals: what each part paid for (cache writes, reads, output), its
context sizes, what filled the contexts of the sessions, every subagent, cache rebuilds with the wait
before them, the largest tool results and repeated reads.

Parts that are not a session of their own: "Finish" starts where the working
session archives the change or commits; "<Phase>: woken by notes" is a session answering notes about the
sessions it started, after its own work was over. The first session of a bootstrap
holds two phases: "Foundation" starts where it creates the repository or its branch.

Usage: bash py.sh token_audit.py <change-name> [--flow feature|fix|chore|spike|explain|release|bootstrap] [--project <root>]
       [--base <git ref>] [--current] [--sessions <id> <id> ...]
       [--log --size S|M|L] [--out <file.md>]
       [--review-findings N --review-serious N] [--user-remarks N] [--late-questions N] [--fix-of <change-name>]

--current adds the session the script runs in, whatever its title (a first
session that could not be renamed has no "<name>: <Label>" title). --log records the result as one line of
~/.claude/dpr/token-log.jsonl; a re-run for the same change replaces its line.
--out writes the pull request section: the table, then the signals in <details>.

The quality counters are logged as given; one left out is null, "not known", and a re-run keeps the
number logged before. --fix-of names the change a fix repairs: "later_fixes" of that change is
counted from these names. Lines logged before the counters existed have no such fields.

Prices are list prices per million tokens (input, 5m cache write, 1h cache write,
cache read, output); they match the totalCostUSD Claude Code records itself.
"""
import argparse, collections, contextlib, datetime, glob, io, json, os, re, subprocess, sys

# The phases of each flow, in order. The first one is the session the user
# started, titled by the flow ("<name>: Feature", "<name>: Fix", "<name>: Chore", "<name>: Spike", "<name>: Explain", "<name>: Release", "bootstrap: Plan") or not renamed at all. 'detail' phases show their subagents split by kind.
FLOWS = {
    'feature': {'phases': ['Grill', 'Propose', 'Apply', 'Finish'], 'detail': {'Apply'}},
    'fix': {'phases': ['Diagnose', 'Propose', 'Apply', 'Finish'], 'detail': {'Apply'}},
    'chore': {'phases': ['Plan', 'Propose', 'Apply', 'Finish'], 'detail': {'Apply'}},
    'spike': {'phases': ['Research', 'Finish'], 'detail': {'Research'}},  # one session as a rule
    'explain': {'phases': ['Explain', 'Finish'], 'detail': {'Explain'}},  # the same
    # 'whole': commits come all along the way, so none of them starts a finish; and only the exact titles count,
    # because release-1.2.1 is also the beginning of release-1.2.10.
    'release': {'phases': ['Release', 'Rollout', 'Close'], 'detail': set(), 'whole': True},
    # 'split': the command that moves the first session, and one that resumes it, to the second phase.
    'bootstrap': {'phases': ['Plan', 'Foundation', 'Propose', 'Apply', 'Finish'], 'detail': {'Plan', 'Foundation', 'Apply'},
                  'split': re.compile(r'(^|[;&|\n])\s*git (init|switch -c|checkout -b)\b')},
}
CODE = (r'\.(ts|tsx|js|jsx|mjs|cjs|vue|svelte|css|scss|html|sql|py|cs|fs|java|kt|kts|swift|go|rs|rb|php'
        r'|c|h|cc|cpp|hpp|m|mm|dart|ex|exs|scala|lua|sh|ps1)$')
# Where a file a session reads belongs, the first match wins.
SOURCES = [('saved output', r'/tool-results/'), ('skills', r'\.claude/(dpr|skills)/'), ('specs', r'openspec/specs|(^|/)spec\.md$'),
           ('change files', r'openspec/changes|\.git/dpr/'), ('docs', r'\.(md|mdx|txt|html)$|(^|/)docs/'),
           ('code', CODE), ('code', r'(^|/)(src|tests?|app|lib|packages|scripts)/')]
CHARS = 2.5  # characters of a tool result per token, measured on 149 calls: 2.1 to 2.8 in the middle 80%
QUALITY = ['review_findings', 'review_serious', 'user_remarks', 'late_questions']
SINGLE = 'Single session'  # the whole change ran in one session
LOG = os.path.expanduser('~/.claude/dpr/token-log.jsonl')
# Commands that start the finish. An S change is archived before the user's check, so there only the commit counts.
# Without either, the finish starts at the audit itself. An empty commit is the root commit of a new repository.
FINISHING = re.compile(r'(^|[;&|\n])\s*(openspec archive|git commit(?![^;&|\n]*--allow-empty)|(?:python3?|bash \S*py\.sh) \S*token_audit\.py)\b')
FINISHING_SINGLE = re.compile(r'(^|[;&|\n])\s*(git commit(?![^;&|\n]*--allow-empty)|(?:python3?|bash \S*py\.sh) \S*token_audit\.py)\b')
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
                parents += [s['id'] for s in d.get('sessions') or [] if s.get('id') and s['id'] not in parents]
            if not first and d.get('timestamp'):
                first = d['timestamp']
        meta[sid] = (title, parents, first or '')
    return meta


def norm(text):
    return re.sub(r'[-_\s]+', ' ', text.lower())


def find_sessions(meta, name, phases, exact=False):
    if exact:  # "bootstrap" is a common word, a version the beginning of another: only the titles "bootstrap: <Label>"
        return {sid for sid, (t, _, _) in meta.items() if norm(t).strip() in {norm(f'{name}: {p}') for p in phases}}
    low = norm(name)  # "report-indicator-overlays" also matches the title "Report indicator overlays"
    picked = {sid for sid, (t, _, _) in meta.items() if low in norm(t)}
    for sid, (t, parents, _) in meta.items():
        if phase_of(t, phases) != phases[0] and low in norm(t):
            picked.update(p for p in parents if p in meta)  # the first session
    return picked


def phase_of(title, phases):
    low = title.lower().strip()
    for p in phases[1:]:  # "<name>: Apply", or "Apply: <name>" in older changes
        if low.endswith(': ' + p.lower()) or low.startswith(p.lower() + ':'):
            return p
    return phases[0]


def session_phase(sid, meta, sids, phases):
    """In older changes the code phase of a fix is titled "Fix: <name>"; it was started by
    another session of the same change."""
    title, parents, _ = meta[sid]
    if title.lower().startswith('fix:') and any(p in sids and p != sid for p in parents):
        return 'Apply'
    return phase_of(title, phases)


def sub_info(meta_path):
    """(kind, description) of a subagent, from the description it was started with."""
    try:
        with open(meta_path, encoding='utf-8') as f:
            m = json.load(f)
    except (OSError, ValueError):
        return 'other', '?'
    name = m.get('description') or '?'
    d = name.lower()
    if m.get('spawnDepth', 1) > 1:
        kind = 'nested'
    elif d.startswith('review:'):
        kind = 'review'
    elif re.match(r'(review )?fix', d):
        kind = 'fixes'
    elif re.search(r'\bgroup \w', d):
        kind = 'groups'
    elif re.search(r'\bfixes\b', d):
        kind = 'fixes'
    elif 'review' in d:
        kind = 'review'
    elif d.startswith('implement'):
        kind = 'groups'
    elif m.get('agentType') in ('Explore', 'web-fetch'):
        kind = 'research'
    else:
        kind = 'other'
    return kind, name


class Part:
    """Signals of one table row (phase part), summed over its transcripts."""

    def __init__(self):
        self.calls = self.ctx = self.peak = self.contexts = self.start = 0
        self.usd = self.write_usd = self.read_usd = self.out_usd = 0.0
        self.rebuilds, self.rebuild_usd = 0, 0.0
        self.models = collections.defaultdict(lambda: [0, 0.0])  # model -> [calls, usd]
        self.filled = collections.Counter()  # source -> tokens it brought into the contexts of sessions


def call_key(name, inp, project):
    """The full text of a tool call: the same key means the same call."""
    if name == 'Read':
        arg = inp.get('file_path', '')
        if 'tool-results' in arg:
            arg = 'saved output ' + os.path.basename(arg.replace('\\', '/'))
        if inp.get('offset') or inp.get('limit'):
            arg += f":{inp.get('offset') or 1}+{inp.get('limit') or ''}"
    elif name in ('Bash', 'PowerShell'):
        name, arg = 'shell:', re.sub(r'^\s*cd [^;&\n]+(&&|;|\n)\s*', '', inp.get('command', ''))
    elif name == 'Grep':
        arg = f"{inp.get('pattern', '')} in {inp.get('path', '.')}"
    elif name in ('Agent', 'Task'):
        arg = inp.get('description', '')
    else:
        arg = next((v for v in inp.values() if isinstance(v, str)), '')
    root = os.path.abspath(project)
    for r in (root, root.replace('\\', '/')):
        arg = arg.replace(r + os.sep, '').replace(r + '/', '')
    return f"{name} {' '.join(arg.split())}".strip()


def sources(name, inp):
    """Where a tool result comes from: {source: share}. A command that prints several files is split evenly by them."""
    if name == 'Skill':
        return {'skills': 1}
    if name in ('Agent', 'Task'):
        return {'subagent reports': 1}
    text = str(inp.get('command') or inp.get('file_path') or inp.get('path') or '').replace('\\', '/')
    found = collections.Counter()
    for word in re.findall(r'[^\s;|&<>()"\'=]+', text):
        kind = next((kind for kind, pattern in SOURCES if re.search(pattern, word)), None)
        if kind:
            found[kind] += 1
    if re.search(r'\bopenspec (instructions|status|validate|show|list|new|context)', text):
        found['openspec CLI'] += 1
    return {kind: n / sum(found.values()) for kind, n in found.items()} or {'other tools': 1}


def user_text(content):
    """What a user turn says; '' for a turn that only carries tool results."""
    if isinstance(content, str):
        return content
    return ' '.join(c.get('text', '') for c in content or [] if isinstance(c, dict) and c.get('type') == 'text')


def minutes(a, b):
    try:
        f = lambda t: datetime.datetime.fromisoformat(t[:19])
        return (f(b) - f(a)).total_seconds() / 60
    except (TypeError, ValueError):
        return 0


def text_len(content):
    if isinstance(content, str):
        return len(content)
    return sum(len(c.get('text', '')) for c in content or [] if isinstance(c, dict))


def first_time(path):
    return next((d['timestamp'] for d in read_jsonl(path) if d.get('timestamp')), '')


def fill(filled, grown, out, came, first):
    """Share out what a context grew by between two calls: the answer itself, then what came after it, by size."""
    if first:
        filled['start'] += grown
        return
    if grown <= 0:  # compacted, or a part of it was dropped
        return
    own = min(out, grown)
    filled['own output'] += own
    chars = sum(n for n, _ in came)
    results = min(grown - own, chars / 2)  # more than that did not come from the text: reminders, tool lists
    filled['messages and reminders'] += grown - own - results
    for n, kinds in came:
        for kind, share in kinds.items():
            filled[kind] += results * n * share / (chars or 1)


def scan(path, seen, parts, sig, key, project, finish=None, woken=None, agent=None, split=None):
    """Add one transcript to the parts. `key` is its part; `finish` and `woken` are the
    parts its calls go to after it archives the change or commits, or while it answers notes;
    `split` is (command pattern, part) for a session that holds two phases."""
    uses, reads = {}, collections.Counter()
    base_key, note, prev, prev_ts = key, False, None, None
    came, last_id, last_out = [], None, 0  # what came since the last call: [(characters, sources)]
    calls = {}
    own = {'usd': 0.0, 'calls': 0, 'start': 0, 'peak': 0, 'model': None}
    for d in read_jsonl(path):
        m = d.get('message') or {}
        content = m.get('content')
        if d.get('type') == 'user':
            text = user_text(content).strip()
            has_result = isinstance(content, list) and any(
                isinstance(c, dict) and c.get('type') == 'tool_result' for c in content)
            if text and not has_result:
                if 'you started (local_' in text[:400]:
                    note = True
                elif not text.startswith('<system-reminder>'):
                    note = False
            came.append((len(text), {'skills' if text.startswith('Base directory for this skill') else 'messages and reminders': 1}))
            for c in content if isinstance(content, list) else []:
                if isinstance(c, dict) and c.get('type') == 'tool_result':
                    came.append((text_len(c.get('content')), calls.get(c.get('tool_use_id'), {'other tools': 1})))
                if isinstance(c, dict) and c.get('type') == 'tool_result' and c.get('tool_use_id') not in sig['results_seen']:
                    sig['results_seen'].add(c.get('tool_use_id'))
                    sig['results'].append((text_len(c.get('content')), uses.get(c.get('tool_use_id'), '?'), base_key[1]))
            continue
        if d.get('type') != 'assistant':
            continue
        u = m.get('usage')
        mid = m.get('id') or d.get('requestId')
        fam, p = price(m.get('model'))
        if u and p and mid not in seen:
            seen.add(mid)
            part_key = woken if note and woken else base_key
            part = parts[part_key]
            w5 = (u.get('cache_creation') or {}).get('ephemeral_5m_input_tokens', 0)
            wr = u.get('cache_creation_input_tokens', 0)
            rd = u.get('cache_read_input_tokens', 0)
            write = (w5 * p[1] + (wr - w5) * p[2]) / 1e6
            read = (u.get('input_tokens', 0) * p[0] + rd * p[3]) / 1e6
            out = u.get('output_tokens', 0) * p[4] / 1e6
            usd = write + read + out
            ctx = u.get('input_tokens', 0) + wr + rd
            part.calls += 1
            part.ctx += ctx
            part.peak = max(part.peak, ctx)
            part.usd += usd
            part.write_usd += write
            part.read_usd += read
            part.out_usd += out
            part.models[fam][0] += 1
            part.models[fam][1] += usd
            if agent is None:
                fill(part.filled, ctx if prev is None else ctx - prev, last_out, came, prev is None)
            came, last_id, last_out = [], mid, 0
            if prev is None:
                part.contexts += 1
                part.start += ctx
                own.update(start=ctx, model=fam)
            elif wr > 20000 and prev - rd > 20000:
                # A cached prefix was written again: the cache expired or the context was compacted.
                lost = min(prev - rd, wr) * write / wr
                part.rebuilds += 1
                part.rebuild_usd += lost
                sig['rebuilds'].append((lost, part_key[1], agent, minutes(prev_ts, d.get('timestamp')), ctx < prev * 0.7))
            own['usd'] += usd
            own['calls'] += 1
            own['peak'] = max(own['peak'], ctx)
            prev = ctx
        if u and mid == last_id:
            last_out = max(last_out, u.get('output_tokens', 0))
        prev_ts = d.get('timestamp') or prev_ts
        for c in content or []:
            if isinstance(c, dict) and c.get('type') == 'tool_use' and c.get('id') not in uses:
                inp = c.get('input') or {}
                uses[c.get('id')] = call_key(c.get('name'), inp, project)
                calls[c.get('id')] = sources(c.get('name'), inp)
                if c.get('name') == 'Read':
                    reads[uses[c.get('id')]] += 1
                if split and base_key == key and split[0].search(str(inp.get('command') or '')):
                    base_key, sig['split'] = split[1], d.get('timestamp') or ''
                if finish and (FINISHING_SINGLE if base_key[1].startswith(SINGLE) else FINISHING).search(str(inp.get('command') or '')):
                    base_key = finish
    sig['rereads'] += [(n, arg, base_key[1]) for arg, n in reads.items() if n > 1]
    return own


def k(n):
    return f'{n / 1000:.0f}K'


def print_signals(parts, sig, agents):
    total = sum(p.usd for p in parts.values()) or 1
    split = [sum(getattr(p, f) for p in parts.values()) / total * 100 for f in ('write_usd', 'read_usd', 'out_usd')]
    print('Whole change: cache writes {:.0f}%, cache reads {:.0f}%, output {:.0f}% of the cost.\n'.format(*split))
    print('| Part | Contexts | Calls | Start ctx | Avg ctx | Peak ctx | Writes $ | Reads $ | Output $ | Rebuilds |')
    print('|---|---|---|---|---|---|---|---|---|---|')
    for (_, label), p in sorted(parts.items()):
        if p.calls:
            start = k(p.start / p.contexts) if p.contexts else '-'
            reb = f'{p.rebuilds} (${p.rebuild_usd:.2f})' if p.rebuilds else '0'
            print(f'| {label} | {p.contexts or "-"} | {p.calls} | {start} | {k(p.ctx / p.calls)} | {k(p.peak)} | '
                  f'{p.write_usd:.2f} | {p.read_usd:.2f} | {p.out_usd:.2f} | {reb} |')
    rows = [(label, p) for (_, label), p in sorted(parts.items()) if sum(p.filled.values()) > 20000]
    if rows:
        print('\nWhat filled the contexts of the sessions, in tokens (start: tools, system prompt, CLAUDE.md, the first message):')
        for label, p in rows:
            print(f'- {label}: ' + ', '.join(f'{kind} {k(n)}' for kind, n in p.filled.most_common() if n >= 1000))
    if agents:
        print('\n| Subagent | Part | Model | Calls | Start ctx | Peak ctx | USD |\n|---|---|---|---|---|---|---|')
        for a in agents:
            print(f"| {a['name'].replace('|', '/')} | {a['part']} | {a['model']} | {a['calls']} | "
                  f"{k(a['start'])} | {k(a['peak'])} | {a['usd']:.2f} |")
    if sig['rebuilds']:
        print('\nCache rebuilds, dearest first (what was written again, after how long a wait):')
        for usd, label, agent, gap, compacted in sorted(sig['rebuilds'], key=lambda r: -r[0])[:8]:
            print(f"- ${usd:.2f}  {label}{f' / {agent}' if agent else ''}, after {gap:.0f} min"
                  f"{', context compacted' if compacted else ''}")
    groups = collections.defaultdict(lambda: [0, 0, set()])  # call -> [chars, count, parts]
    for n, arg, label in sig['results']:
        groups[arg][0] += n
        groups[arg][1] += 1
        groups[arg][2].add(label)
    big = sorted(groups.items(), key=lambda g: -g[1][0])[:8]
    if big:
        print(f'\nHeaviest tool results, identical calls summed (about chars/{CHARS} tokens):')
        for arg, (n, cnt, labels) in big:
            print(f"- {n / CHARS / 1000:.1f}K  {cnt}x  `{arg[:110].replace('`', chr(39))}`  ({', '.join(sorted(labels))})")
    rr = sorted(sig['rereads'], key=lambda r: -r[0])[:5]
    if rr:
        print('\nThe same range of a file read again in one context:')
        for n, arg, label in rr:
            print(f'- {n}x  {arg}  ({label})')


def skills_version():
    """Commit of the skills repository this script is linked from: tells apart changes made
    before and after an edit of the skills."""
    here = os.path.dirname(os.path.realpath(__file__))
    try:
        return subprocess.run(['git', '-C', here, 'describe', '--always', '--dirty'],
                              capture_output=True, text=True, check=True).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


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


def log_key(e):
    return e.get('project'), e.get('flow'), e.get('name')


def read_log():
    """[line, its object or None if it is not ours to touch]"""
    if not os.path.exists(LOG):
        return []
    rows = []
    with open(LOG, encoding='utf-8') as f:
        for line in f:
            if not line.strip():
                continue
            try:
                e = json.loads(line)
            except ValueError:
                e = None
            rows.append([line.rstrip('\n'), e if isinstance(e, dict) else None])
    return rows


def write_log(entry):
    """One JSON line per change; the line of an earlier run for the same change is replaced.
    Returns whether the change named by `fix_of` is in the log."""
    rows = [r for r in read_log() if not r[1] or log_key(r[1]) != log_key(entry)]
    rows.append(['', entry])
    ours = [r for r in rows if r[1] and r[1].get('project') == entry['project']]
    fixes = collections.Counter()  # id of the repaired change's row -> number of its fixes
    found = False
    for _, e in ours:
        if e.get('fix_of'):
            same = [r for r in ours if r[1].get('name') == e['fix_of'] and r[1] is not e]
            # A fix may bear the name of the feature it repairs: the feature is meant.
            same = [r for r in same if r[1].get('flow') != 'fix'] or same
            if same:
                fixes[id(same[-1])] += 1
                found = found or e is entry
    for r in ours:
        n = fixes[id(r)]
        if r[1] is entry or n != (r[1].get('later_fixes') or 0):
            r[1]['later_fixes'] = n
            r[0] = json.dumps(r[1], ensure_ascii=False)
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    tmp = LOG + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        f.write('\n'.join(r[0] for r in rows) + '\n')
    os.replace(tmp, LOG)
    return found


def count(text):
    n = int(text)
    if n < 0:
        raise ValueError
    return n


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('name')
    ap.add_argument('--project', default='.')
    ap.add_argument('--base', help='git ref to count changed code lines against, e.g. develop')
    ap.add_argument('--flow', choices=sorted(FLOWS), default='feature')
    ap.add_argument('--current', action='store_true', help='include the session this runs in')
    ap.add_argument('--log', action='store_true', help='record the result in ' + LOG)
    ap.add_argument('--size', choices=['S', 'M', 'L'], help='size of the change, for the log')
    ap.add_argument('--out', help='write the pull request section to this file')
    ap.add_argument('--sessions', nargs='*', help='session ids (prefixes) instead of the title search')
    ap.add_argument('--review-findings', type=count, help='real findings of the review')
    ap.add_argument('--review-serious', type=count, help='the serious ones among them')
    ap.add_argument('--user-remarks', type=count, help="corrections asked for at the user's check")
    ap.add_argument('--late-questions', type=count, help='questions on behaviour or scope after the grilling')
    ap.add_argument('--fix-of', help='name of the change this fix repairs')
    a = ap.parse_args()
    if a.fix_of and a.flow != 'fix':
        ap.error('--fix-of needs --flow fix')
    if a.review_serious is not None and (a.review_findings is None or a.review_serious > a.review_findings):
        ap.error('--review-serious is a part of --review-findings')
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
        sids = find_sessions(meta, a.name, phases, exact='split' in flow or 'whole' in flow)
    if a.current:
        cur = os.environ.get('CLAUDE_CODE_SESSION_ID')
        if cur in meta:
            sids.add(cur)
        else:
            print(f'Current session not found in {base}: the table may be incomplete.\n')
    if not sids:
        print(f'No sessions found for "{a.name}" in {base}')
        return 1

    split = flow.get('split')
    single = not split and len(sids) == 1 and session_phase(min(sids), meta, sids, phases) == phases[0]
    order = [SINGLE, phases[-1]] if single else phases
    detail = {SINGLE} if single else flow['detail']
    has_apply = any(session_phase(s, meta, sids, phases) == 'Apply' for s in sids)
    seen, agents = set(), []
    parts = collections.defaultdict(Part)
    sig = {'results': [], 'results_seen': set(), 'rereads': [], 'rebuilds': [], 'split': None}
    for sid in sorted(sids, key=lambda s: meta[s][2]):
        ph = SINGLE if single else session_phase(sid, meta, sids, phases)
        if split and ph == phases[0] and sig['split'] is not None:
            ph = phases[1]  # an earlier session had already begun the second phase
        cuts = split and ph == phases[0]
        # The first session of a bootstrap commits its foundation: no finish there if an apply session follows.
        finishes = ph in detail and 'whole' not in flow and (not split or ph == 'Apply' or not has_apply)
        i = order.index(ph)
        main_label = f'{ph}: conductor' if ph == 'Apply' and a.flow in ('feature', 'bootstrap') else f'{ph}: main' if ph in detail else ph
        scan(os.path.join(base, sid + '.jsonl'), seen, parts, sig, (i, main_label), a.project,
             finish=(len(order) - 1, phases[-1]) if finishes else None, woken=(i, f'{ph}: woken by notes'),
             split=(split, (1, f'{phases[1]}: main')) if cuts else None)
        for sf in sorted(glob.glob(os.path.join(base, sid, 'subagents', '*.jsonl')), key=os.path.getmtime):
            kind, name = sub_info(sf[:-6] + '.meta.json')
            if cuts and sig['split'] is not None and first_time(sf) >= sig['split']:
                sub_ph, sub_i = phases[1], 1
            else:
                sub_ph, sub_i = ph, i
            label = f'{sub_ph}: {kind}' if sub_ph in detail else f'{sub_ph}: subagents'
            own = scan(sf, seen, parts, sig, (sub_i, label), a.project, agent=name)
            if own['calls']:
                agents.append({'name': name, 'part': label, **own, 'usd': round(own['usd'], 2)})

    total = sum(p.usd for p in parts.values())
    by_model = collections.Counter()
    for p in parts.values():
        for fam, (_, usd) in p.models.items():
            by_model[fam] += usd
    lines = code_lines(a.project, a.base) if a.base else None
    version = skills_version()
    project_name = os.path.basename(os.path.abspath(a.project))
    logged = next((e for _, e in read_log() if e and log_key(e) == (project_name, a.flow, a.name)), {})
    quality = {q: getattr(a, q) for q in QUALITY}
    if a.review_findings is None:  # the two numbers of a review stay together
        quality.update({q: logged.get(q) for q in QUALITY[:2]})
    quality.update({q: logged.get(q) for q in QUALITY[2:] if quality[q] is None})
    fix_of = a.fix_of or logged.get('fix_of')
    table, signals = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(table):
        print('| Phase | Model | Calls | USD | Share |\n|---|---|---|---|---|')
        for (_, label), p in sorted(parts.items()):
            for fam, (n, usd) in sorted(p.models.items(), key=lambda x: -x[1][1]):
                print(f'| {label} | {fam} | {n} | {usd:.2f} | {usd / (total or 1) * 100:.0f}% |')
        print(f'| **Total** | | | **{total:.2f}** | |\n')
        print('By model: ' + ', '.join(f'{f} ${v:.2f} ({v / (total or 1) * 100:.0f}%)' for f, v in by_model.most_common()))
        if lines and lines[0]:
            # A fix is judged by its total: a two-line fix makes the cost per line meaningless.
            per = f'; ${total / lines[0] * 1000:.2f} per 1K lines' if a.flow == 'feature' else ''
            print(f'Changed code lines vs {a.base}: {lines[0]} ({lines[1]} in tests){per}')
        q = ['?' if quality[f] is None else quality[f] for f in QUALITY]
        print(f"Quality: review findings {q[0]} ({q[1]} serious), user's remarks {q[2]}, questions after the grilling {q[3]}"
              + (f'; a fix of {fix_of}' if fix_of else ''))
        print(f"Flow {a.flow}, size {a.size or '?'}, sessions {len(sids)}, skills {version or '?'}. "
              'USD are API-equivalent list prices, a proxy for the subscription limit; '
              'what the session spends after this run is not counted.')
    with contextlib.redirect_stdout(signals):
        print_signals(parts, sig, agents)
    print(f'### Token audit: {a.name}\n\n{table.getvalue()}')
    print('Sessions: ' + ', '.join(f'{meta[s][0] or s[:8]} ({s[:8]})' for s in sorted(sids, key=lambda s: meta[s][2])))
    print('\n#### Signals\n\n' + signals.getvalue())
    if a.out:
        with open(a.out, 'w', encoding='utf-8') as f:
            f.write(f'## Token audit\n\n{table.getvalue()}\n<details><summary>Signals</summary>\n\n'
                    f'{signals.getvalue()}\n</details>\n')
        print(f'Pull request section written to {a.out}')
    if a.log:
        found = write_log({
            'date': datetime.date.today().isoformat(), 'project': project_name,
            'flow': a.flow, 'name': a.name, 'size': a.size, 'usd': round(total, 2),
            'by_model': {k: round(v, 2) for k, v in by_model.most_common()},
            'skills': version,
            'by_part': {label: {'usd': round(p.usd, 2), 'write_usd': round(p.write_usd, 2),
                                'read_usd': round(p.read_usd, 2), 'output_usd': round(p.out_usd, 2),
                                'calls': p.calls, 'contexts': p.contexts, 'avg_context': round(p.ctx / p.calls),
                                'peak_context': p.peak, 'rebuilds': p.rebuilds, 'rebuild_usd': round(p.rebuild_usd, 2),
                                'filled': {kind: round(n) for kind, n in p.filled.most_common() if n >= 1000}}
                        for (_, label), p in sorted(parts.items()) if p.calls},
            'subagents': agents,
            'code_lines': lines[0] if lines else None, 'test_lines': lines[1] if lines else None,
            'sessions': len(sids), **quality, 'fix_of': fix_of})
        print(f'\nRecorded in {LOG}')
        if fix_of and not found:
            print(f'No change "{fix_of}" of this project in the log: its later fixes are not counted.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
