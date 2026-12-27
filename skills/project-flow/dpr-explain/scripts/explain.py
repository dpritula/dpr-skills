#!/usr/bin/env python3
"""The mechanical part of /dpr-explain: counts the project, finds what is out of date, checks the text, builds the page.

Run it anywhere in the project. It writes only to .dpr/explain/ of the project, which it keeps out of git.

  inventory [--only <folder or file> ...]   modules by size, packed into batches of one reader each; entry points,
                                            manifests, docs and what was left out
  init <page>                               the folder of a page: "project", or the kebab-case name of a topic
  stale <page>                              sections whose files changed since the last build, and code no section covers
  check <page>                              what is wrong in the text: files, names, commands, secrets, form
  build <page> [--confirm <id> ...]         check, then write <page>.html and <page>/page.txt. --confirm: the files of
                                            this section changed, but its text was read again and still holds

A page is .dpr/explain/<page>/: page.json (title, summary, language, depth, reader; "labels" for a language other than
en and ru) and sections/<number>-<id>.md. A folder of the same name beside a section holds the blocks inside it. A section:

  # <Title> | <summary>
  Sources: `<file or folder>`, `<file or folder>`

  <text>
  ## <Title of an inner block> | <summary>
  <text>

Usage: bash py.sh explain.py <command> ...    Exit code: 0 fine, 1 something to fix.
"""
import argparse, collections, datetime, hashlib, json, os, re, shlex, sys
from pathlib import Path, PurePosixPath

HERE = os.path.dirname(os.path.realpath(__file__))
sys.path.insert(0, os.path.join(HERE, *['..'] * 4, 'shared', 'scripts'))
sys.path.insert(0, HERE)
from journal import find_root, git, keep_out_of_git  # noqa: E402
import render  # noqa: E402

MODULE, BATCH = 1500, 4000  # lines: a folder above the first is split, a reader gets up to the second
SNIPPET, GIST = 15, 160     # lines of a code fragment, characters of a summary
BIG = 1_000_000             # bytes; a larger file is not source code

CODE = set('ts tsx js jsx mjs cjs vue svelte css scss less html sql py cs fs vb java kt kts swift go rs rb php c h cc cpp hpp '
           'm mm dart ex exs erl scala clj lua r jl sh bash ps1 bat tf proto graphql prisma razor cshtml xaml gd sol zig'.split())
SKIP = re.compile(r'(^|/)(node_modules|vendor|third_party|dist|build|out|target|bin|obj|coverage|generated|__generated__|Pods|'
                  r'\.git|\.dpr|\.venv|venv|__pycache__|\.next|\.nuxt|\.idea|\.vs)/|\.min\.\w+$|\.(g|freezed|generated|designer|pb)\.\w+$|_pb2?\.\w+$', re.I)
TEST = re.compile(r'(^|/)(tests?|__tests__|e2e|spec|specs)/|\.(test|spec)\.\w+$|_test\.\w+$|(^|/)test_[^/]+$|Tests?\.\w+$')
MANIFEST = re.compile(r'(^|/)(package\.json|pyproject\.toml|requirements[\w-]*\.txt|go\.mod|Cargo\.toml|pom\.xml|build\.gradle(\.kts)?|Gemfile|'
                      r'composer\.json|pubspec\.yaml|[^/]+\.(csproj|sln|slnx)|Makefile|justfile|Dockerfile[^/]*|(docker-)?compose[^/]*\.ya?ml)$')
ENTRY = re.compile(r'(^|/)(main|index|app|server|program|startup|manage|cli|__main__|wsgi|asgi)\.\w+$', re.I)
DOC = re.compile(r'\.(md|mdx|rst|adoc)$', re.I)

SECRETS = [('a private key', r'-----BEGIN [A-Z ]*PRIVATE KEY'), ('a cloud key', r'\b(AKIA|ASIA)[0-9A-Z]{16}\b|\bAIza[\w-]{35}'),
           ('a token', r'\b(gh[pousr]_\w{20,}|github_pat_\w{20,}|xox[abprs]-[\w-]{10,}|sk-[\w-]{20,}|sk_live_\w+|eyJ[\w-]{10,}\.[\w-]{10,}\.)'),
           ('a password in an address', r'\w+://[^/\s:@`]+:[^/\s@`{}$<>]+@'),
           ('a value of a secret', r'''(?i)\b[\w-]*(password|passwd|secret|api_?key|token)["']?\s*[:=]\s*["'][^"'\s${}<>]{6,}["']''')]


# The project

class Project:
    def __init__(self):
        top = git('.', 'rev-parse', '--show-toplevel')
        self.root = Path(top or os.getcwd()).resolve()
        listed = git(str(self.root), '-c', 'core.quotePath=false', 'ls-files', '-co', '--exclude-standard') if top else None
        if listed is None:
            found = []
            for folder, folders, names in os.walk(self.root):
                base = Path(folder).relative_to(self.root).as_posix()
                folders[:] = [f for f in folders if not SKIP.search(f'{f}/')]
                found += [n if base == '.' else f'{base}/{n}' for n in names]
        else:
            found = listed.splitlines()
        self.files = sorted({f for f in found if not f.startswith('.dpr/') and (self.root / f).is_file()})
        self.known = set(self.files)
        self.folders = {p.as_posix() for f in self.files for p in PurePosixPath(f).parents} - {'.'}
        self._words, self._code = None, {}
        main, common = find_root(str(self.root))
        self.pages, self.common = Path(main) / '.dpr' / 'explain', common

    def text(self, file):
        path = self.root / file
        if path.stat().st_size > BIG:
            return ''
        data = path.read_bytes()
        return '' if b'\0' in data[:4000] else data.decode('utf-8-sig', 'replace').replace('\r\n', '\n')

    def is_code(self, file):
        if file not in self._code:
            self._code[file] = (file.rsplit('.', 1)[-1].lower() in CODE and not SKIP.search(file)
                                and '@generated' not in self.text(file)[:600] and '<auto-generated' not in self.text(file)[:600])
        return self._code[file]

    def under(self, source):
        """The files a source means: itself, or everything in the folder."""
        source = source.rstrip('/')
        if source in self.known:
            return [source]
        return [f for f in self.files if source in ('.', '') or f.startswith(source + '/')]

    def words(self):
        """Every word of the project outside its docs: a name in the text must be one of them."""
        if self._words is None:
            self._words = set()
            for f in self.files:
                self._words.update(PurePosixPath(f).name.split('.'))
                if not DOC.search(f):
                    self._words.update(re.findall(r'\w+', self.text(f)))
        return self._words

    def mentions(self, text):
        return any(text in self.text(f) for f in self.files if not DOC.search(f))


def digest(text):
    return hashlib.sha256(text.encode('utf-8')).hexdigest()[:16]


# Inventory

def modules_of(project, files, folder=''):
    """[(name, files, lines)]: a folder small enough is one module, a larger one is split into what it holds."""
    lines = {f: project.text(f).count('\n') + 1 for f in files}

    def split(folder, files):
        total = sum(lines[f] for f in files)
        if folder and total <= MODULE:
            return [(folder, files, total)]
        loose, inner = [], collections.defaultdict(list)
        for f in files:
            head, slash, _ = f[len(folder) + 1 if folder else 0:].partition('/')
            (inner[head] if slash else loose).append(f)
        found = [m for name in sorted(inner) for m in split(f'{folder}/{name}' if folder else name, inner[name])]
        for f in [f for f in loose if lines[f] > MODULE]:
            loose.remove(f)
            found.append((f, [f], lines[f]))
        if loose:
            found.append((f'{folder or "."} (files)', loose, sum(lines[f] for f in loose)))
        return found

    return split(folder, files)


def inventory(project, only):
    chosen = [f for s in only for f in project.under(s)] if only else project.files
    missing = [s for s in only or [] if not project.under(s)]
    if missing:
        print('Not in the project:', ', '.join(missing))
        return 1
    code = [f for f in dict.fromkeys(chosen) if project.is_code(f) and not TEST.search(f)]
    batches = []
    for m in modules_of(project, code):
        if batches and sum(x[2] for x in batches[-1]) + m[2] <= BATCH:
            batches[-1].append(m)
        else:
            batches.append([m])
    total = sum(m[2] for b in batches for m in b)
    print(f'{sum(map(len, batches))} modules, {len(code)} files of code, {total} lines, {len(batches)} batches of up to {BATCH} lines')
    for n, batch in enumerate(batches, 1):
        print(f'\nBatch {n}: {sum(m[2] for m in batch)} lines')
        for name, files, lines in batch:
            print(f'  {name}: {len(files)} files, {lines} lines')
    if only:
        return 0

    def show(title, found, limit=40):
        if found:
            print(f'\n{title} ({len(found)}): ' + ', '.join(found[:limit]) + (' ...' if len(found) > limit else ''))
    show('Entry points by name', [f for f in code if ENTRY.search(f)])
    show('Manifests', [f for f in project.files if MANIFEST.search(f) and not SKIP.search(f)])
    show('CI', [f for f in project.files if re.match(r'\.github/workflows/|\.gitlab-ci|azure-pipelines|Jenkinsfile', f)])
    show('Database', [f for f in code if re.search(r'(^|/)(migrations?|schema)[/.]|\.(sql|prisma)$', f, re.I)])
    show('Docs', [f for f in project.files if DOC.search(f) and not SKIP.search(f) and '/changes/archive/' not in f], 60)
    tests = [f for f in project.files if project.is_code(f) and TEST.search(f)]
    show('Tests, not counted above', sorted({str(PurePosixPath(f).parent) for f in tests}), 20)
    kinds = collections.Counter(f.rsplit('.', 1)[-1] for f in code)
    print('\nLanguages by files:', ', '.join(f'{k} {n}' for k, n in kinds.most_common(8)))
    skipped = [f for f in project.files if f.rsplit('.', 1)[-1].lower() in CODE and not project.is_code(f)]
    show('Generated or foreign code, left out', sorted({'/'.join(f.split('/')[:3]) for f in skipped}), 20)
    return 0


# The page

def read_section(path, parent=None):
    """One file as a block: {id, title, summary, sources, body, parts, own, file}."""
    text = path.read_text(encoding='utf-8-sig').replace('\r\n', '\n').strip()
    name = re.sub(r'^\d+-', '', path.stem)
    id_ = f'{parent}-{name}' if parent else name

    def head(line, mark):
        m = re.fullmatch(re.escape(mark) + r' ([^|]+)\|(.+)', line)
        if not m:
            raise render.Problem(f'{path.name}: "{line[:60]}" must be "{mark} <Title> | <summary>"')
        if len(m[2].strip()) > GIST:
            raise render.Problem(f'{path.name}: the summary of "{m[1].strip()}" is longer than {GIST} characters')
        return m[1].strip(), m[2].strip()

    first, _, rest = text.partition('\n')
    title, summary = head(first, '#')
    m = re.match(r'\s*Sources:(.*)(?:\n|$)', rest)
    if not m or not re.findall(r'`([^`]+)`', m[1]):
        raise render.Problem(f'{path.name}: the line "Sources: `<file or folder>`" is missing under the title')
    section = {'id': id_, 'title': title, 'summary': summary, 'sources': re.findall(r'`([^`]+)`', m[1]),
               'parts': [], 'own': digest(text), 'file': path.name}
    pieces, fenced = [[]], False
    for line in rest[m.end():].split('\n'):
        if line.lstrip().startswith('```'):
            fenced = not fenced
        if not fenced and line.startswith('## '):
            pieces.append([])
        pieces[-1].append(line)
    section['body'] = '\n'.join(pieces[0])
    for piece in pieces[1:]:
        title, summary = head(piece[0], '##')
        slug = re.sub(r'[\W_]+', '-', title.lower()).strip('-')
        section['parts'].append({'id': f'{id_}-{slug}', 'title': title, 'summary': summary, 'sources': [], 'body': '\n'.join(piece[1:]), 'parts': []})
    if path.with_suffix('').is_dir():
        section['parts'] += [read_section(p, id_) for p in sorted(path.with_suffix('').glob('*.md'))]
    return section


def files_of(sections):
    """The blocks that stand in files of their own: each has its sources and its state."""
    for s in sections:
        if 'own' in s:
            yield s
            yield from files_of(s['parts'])


def every(sections):
    for s in sections:
        yield s
        yield from every(s['parts'])


class Page:
    def __init__(self, project, name):
        self.project, self.name, self.folder = project, name, project.pages / name
        if not (self.folder / 'page.json').is_file():
            raise render.Problem(f'no page {name} in {project.pages}: run "init {name}" and write its page.json')
        try:
            self.info = json.loads((self.folder / 'page.json').read_text(encoding='utf-8-sig'))
        except ValueError as e:
            raise render.Problem(f'page.json: {e}')
        if not self.info.get('title') or not self.info.get('summary'):
            raise render.Problem('page.json: "title" and "summary" are needed')
        self.sections = [read_section(p) for p in sorted((self.folder / 'sections').glob('*.md'))]
        if not self.sections:
            raise render.Problem('no sections yet')
        orphans = [d.name for d in (self.folder / 'sections').iterdir() if d.is_dir() and not d.with_name(d.name + '.md').is_file()]
        if orphans:
            raise render.Problem(f'sections/{orphans[0]}/ has no {orphans[0]}.md beside it')
        path = self.folder / 'state.json'
        self.state = json.loads(path.read_text(encoding='utf-8')) if path.is_file() else {}
        self._hash = {}

    def hashes(self, section):
        for f in {f for s in section['sources'] for f in self.project.under(s)} - self._hash.keys():
            data = (self.project.root / f).read_bytes().replace(b'\r\n', b'\n')
            self._hash[f] = hashlib.sha256(data).hexdigest()[:16]
        return {f: self._hash[f] for s in section['sources'] for f in self.project.under(s)}

    def snippet(self, path, first, last):
        if path not in self.project.known:
            raise render.Problem(f'code from {path}: there is no such file')
        lines = self.project.text(path).splitlines()
        if not 1 <= first <= last <= len(lines):
            raise render.Problem(f'code from {path}: it has {len(lines)} lines, not {first}-{last}')
        if last - first >= SNIPPET:
            raise render.Problem(f'code from {path}: {last - first + 1} lines, at most {SNIPPET}')
        found = lines[first - 1:last]
        margin = min((len(l) - len(l.lstrip()) for l in found if l.strip()), default=0)
        return '\n'.join(l[margin:] for l in found)

    def shown(self, section):
        """The fragments of code a section shows, as they are now: text(path, first, last) of each."""
        bodies = [section['body']] + [p['body'] for p in section['parts'] if 'own' not in p]
        return [(p, self.snippet(p, int(a), int(b))) for body in bodies
                for p, a, b in re.findall(r'^\s*```code (.+) (\d+)-(\d+)\s*$', body, re.M)]

    def stale(self):
        """{id: files changed, added or gone since the text was written}"""
        old = self.state.get('sections', {})
        found = {}
        for s in files_of(self.sections):
            if s['id'] in old:
                was, now = old[s['id']]['sources'], self.hashes(s)
                changed = sorted(f for f in was.keys() | now.keys() if was.get(f) != now.get(f))
                if changed:
                    found[s['id']] = changed
        return found

    def uncovered(self):
        covered = {f for s in files_of(self.sections) for f in self.hashes(s)}
        return [f for f in self.project.files if f not in covered and self.project.is_code(f) and not TEST.search(f)]


# Checks

RUNNERS = {'npm', 'pnpm', 'yarn', 'bun'}
OWN = {'install', 'ci', 'i', 'add', 'exec', 'dlx', 'x', 'init', 'create'}  # commands of the runner itself


def check_command(project, line):
    """(problem or None, checked): whether what the command names exists. It is not run."""
    checked = False
    for part in re.split(r'&&|\|\||[;|]', line.lstrip('$> ')):
        try:
            words = shlex.split(part, posix=True)
        except ValueError:
            words = part.split()
        while words and re.match(r'\w+=', words[0]):
            words.pop(0)
        if not words:
            continue
        name, args = words[0], [w for w in words[1:] if not w.startswith('-')]
        if name in RUNNERS and args:
            script = args[1] if args[0] == 'run' and len(args) > 1 else args[0]
            if args[0] in OWN:
                continue
            scripts = set()
            for f in project.files:
                if f.rsplit('/', 1)[-1] == 'package.json':
                    try:
                        scripts |= set(json.loads(project.text(f)).get('scripts', {}))
                    except (ValueError, AttributeError):
                        pass
            if script in scripts:
                checked = True
            elif args[0] == 'run' or name == 'npm':
                return f'no script "{script}" in package.json', True
        elif name in ('make', 'just') and args:
            targets = [f for f in project.files if f.rsplit('/', 1)[-1].lower() in ('makefile', 'justfile', '.justfile')]
            if not any(re.search(rf'^{re.escape(args[0])}\b[^=\n]*:', project.text(f), re.M) for f in targets):
                return f'no target "{args[0]}" for {name}', True
            checked = True
        else:
            named = [w for w in ([name] if name.startswith('./') else []) + args if re.fullmatch(r'(\./)?[\w.-]+(/[\w.-]+)*\.\w+', w)]
            scripts = [w for w in named if w.rsplit('.', 1)[-1] in CODE]
            for w in scripts:
                clean = w[2:] if w.startswith('./') else w
                if clean not in project.known and not any(f.endswith('/' + clean) for f in project.files):
                    return f'no file {w}', True
                checked = True
    return None, checked


def check_code(project, text):
    """What is wrong with one piece of text set as code, or None."""
    if re.search(r'\s', text) or re.match(r'[/@$<{.-](?!github|gitlab|claude|env|dpr)|\w+://', text):
        return None
    path, colon, symbol = text.partition(':')
    path = path.rstrip('/')
    exists = path in project.known or path in project.folders
    if colon and exists:
        if re.match(r'\d', symbol):
            return f'`{text}`: line numbers go out of date, name the function or the class'
        if path in project.known and not all(w in project.text(path) for w in re.findall(r'\w+', symbol)):
            return f'`{text}`: {path} does not contain {symbol}'
        return None
    if exists or colon or re.search(r'[*<>=,+|]', text):
        return None
    if '/' in text or re.search(r'\w\.\w+$', text) and text.rsplit('.', 1)[-1].lower() in CODE | {'json', 'yml', 'yaml', 'toml', 'md', 'xml'}:
        if any(f.endswith('/' + path) for f in project.files) or project.mentions(text):
            return None
        return f'`{text}`: there is no such file, and the code does not mention it'
    m = re.fullmatch(r'(?:\w+(?:\.|::|#))*(\w+)(?:\(\))?', text)
    if m and len(m[1]) > 3 and not m[1].isdigit() and m[1] not in project.words():
        return f'`{text}`: the code has no such name; if it is not from this project, write it without code marks'
    return None


def check(page):
    """(errors, notes)"""
    project, errors, notes = page.project, [], []
    ids = collections.Counter(s['id'] for s in every(page.sections))
    errors += [f'two blocks have the id {i}: change one title' for i, n in ids.items() if n > 1]
    for s in files_of(page.sections):
        where = s['id']
        errors += [f'{where}: the source {x} does not exist' for x in s['sources'] if not project.under(x)]
        try:
            shown = page.shown(s)
        except render.Problem as e:
            errors.append(f'{where}: {e}')
            shown = []
        sources = page.hashes(s)
        errors += [f'{where}: it shows code from {p}, which is not among its sources' for p, _ in shown if p not in sources]
        for b in [s] + [p for p in s['parts'] if 'own' not in p]:
            try:
                render.markdown(b['body'], lambda *a: '')
            except render.Problem as e:
                errors.append(f'{b["id"]}: {e}')
            prose = re.sub(r'^\s*```(\w*)[^\n]*\n(.*?)^\s*```\s*$', '', b['body'], flags=re.S | re.M)
            for code in dict.fromkeys(re.findall(r'`([^`\n]+)`', f'{b["title"]} {b["summary"]}\n{prose}')):
                wrong = check_code(project, code)
                if wrong:
                    errors.append(f'{b["id"]}: {wrong}')
            for link in re.findall(r'\]\(#([^)\s]+)\)', prose):
                if link not in ids:
                    errors.append(f'{b["id"]}: a link to #{link}, which is no block of this page')
            for body in re.findall(r'^\s*```(?:sh|bash|shell|console|powershell)\s*\n(.*?)^\s*```', b['body'], re.S | re.M):
                for line in filter(None, (l.strip() for l in body.splitlines())):
                    if line.startswith('#'):
                        continue
                    wrong, checked = check_command(project, line)
                    if wrong:
                        errors.append(f'{b["id"]}: "{line}": {wrong}')
                    elif not checked:
                        notes.append(f'{b["id"]}: look yourself, this command could not be checked: {line}')
        text = '\n'.join([s['title'], s['summary'], s['body'], *(f'{p["title"]} {p["summary"]}\n{p["body"]}' for p in s['parts'] if 'own' not in p),
                          *(t for _, t in shown)])
        private(text, where, errors, notes)
    private(f'{page.info["title"]}\n{page.info["summary"]}', 'page.json', errors, notes)
    return errors, notes


def private(text, where, errors, notes):
    """Secrets are errors and are not printed; what may be private is for the author to judge."""
    errors += [f'{where}: {what} (not shown here): take it out' for what, pattern in SECRETS if re.search(pattern, text)]
    seen = set(re.findall(r'[\w.+-]+@[\w-]+(?:\.[\w-]+)+', text))
    seen |= {ip for ip in re.findall(r'(?<![\w.])\d{1,3}(?:\.\d{1,3}){3}(?![\w.])', text) if ip not in ('127.0.0.1', '0.0.0.0')}
    seen |= {h for h in re.findall(r'\w+://([\w.-]+)', text) if h != 'localhost' and h != '127.0.0.1'}
    notes += [f'{where}: may the page name {x}?' for x in sorted(seen)]


# Commands

def init(project, name):
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', name):
        print(f'{name}: the name of a page is kebab-case')
        return 1
    if project.common and not keep_out_of_git(str(project.pages.parent.parent), project.common):
        print('Stopped: git would see .dpr/ (is it tracked?)')
        return 1
    folder = project.pages / name
    (folder / 'sections').mkdir(parents=True, exist_ok=True)
    (folder / 'facts').mkdir(exist_ok=True)
    print(folder.as_posix() + (' (it already holds a page)' if (folder / 'state.json').is_file() else ''))
    return 0


def show_stale(page):
    if not page.state:
        print('Never built')
        return 1
    stale, uncovered = page.stale(), page.uncovered()
    total = len(list(files_of(page.sections)))
    print(f'Built {page.state["date"]} at {page.state["commit"] or "no commit"}, depth: {page.info.get("depth", "?")}')
    print(f'{len(stale)} of {total} sections are out of date')
    for id_, files in stale.items():
        print(f'  {id_}: ' + ', '.join(files[:8]) + (f' and {len(files) - 8} more' if len(files) > 8 else ''))
    if uncovered:
        print(f'{len(uncovered)} files of code are in no section: ' + ', '.join(uncovered[:30]) + (' ...' if len(uncovered) > 30 else ''))
    return 0


def report(errors, notes):
    for line in notes:
        print('note:', line)
    for line in errors:
        print(line)
    print(f'{len(errors)} error(s)' if errors else 'OK: files, names and commands exist. Whether the text is true, only the code can tell')
    return 1 if errors else 0


def build(page, confirmed):
    errors, notes = check(page)
    old, new = page.state.get('sections', {}), {}
    stale = page.stale()
    errors += [f'--confirm {c}: no such section' for c in confirmed if c not in {s['id'] for s in files_of(page.sections)}]
    for s in files_of(page.sections):
        try:
            shown = digest('\n'.join(t for _, t in page.shown(s)))
        except render.Problem:
            continue  # already among the errors
        was = old.get(s['id'])
        if s['id'] in stale and was['text'] == s['own']:
            if s['id'] not in confirmed:
                errors.append(f'{s["id"]}: out of date ({", ".join(stale[s["id"]][:5])}): rewrite it, or read it again and --confirm')
            elif was['shown'] != shown:
                errors.append(f'{s["id"]}: the code it shows has moved or changed: correct the lines')
        new[s['id']] = {'text': s['own'], 'shown': shown, 'sources': page.hashes(s)}
    if report(errors, notes):
        return 1
    commit = git(str(page.project.root), 'rev-parse', '--short', 'HEAD')
    if commit and git(str(page.project.root), 'status', '--porcelain'):
        commit += '+'  # with changes that are not committed
    date = datetime.date.today().isoformat()
    document = render.page(page.info, page.sections, page.snippet, f'{date}, {commit}' if commit else date)
    target = page.project.pages / f'{page.name}.html'
    for path, text in ((target, document), (page.folder / 'page.txt', render.plain(document)),
                       (page.folder / 'state.json', json.dumps({'date': date, 'commit': commit, 'sections': new}, indent=1, ensure_ascii=False))):
        with open(path, 'w', encoding='utf-8', newline='\n') as f:
            f.write(text)
    uncovered = page.uncovered()
    if uncovered:
        print(f'{len(uncovered)} files of code are in no section: ' + ', '.join(uncovered[:10]) + (' ...' if len(uncovered) > 10 else ''))
    print(f'{target.as_posix()}: {len(new)} sections, {len(document) // 1024} KB')
    return 0


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest='command', required=True)
    sub.add_parser('inventory').add_argument('--only', nargs='+')
    for command in ('init', 'stale', 'check', 'build'):
        p = sub.add_parser(command)
        p.add_argument('page')
        if command == 'build':
            p.add_argument('--confirm', nargs='+', default=[])
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding='utf-8')
    project = Project()
    try:
        if a.command == 'inventory':
            return inventory(project, a.only)
        if a.command == 'init':
            return init(project, a.page)
        page = Page(project, a.page)
        if a.command == 'stale':
            return show_stale(page)
        return build(page, a.confirm) if a.command == 'build' else report(*check(page))
    except render.Problem as e:
        print(e)
        return 1


if __name__ == '__main__':
    sys.exit(main())
