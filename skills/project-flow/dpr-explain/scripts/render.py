"""Turns the sections of a page of /dpr-explain into one HTML file that works without a network. Used by explain.py.

A section is Markdown: headings from ###, paragraphs, lists, tables, quotes, code blocks, links and:
  ```code <path> <first>-<last>     an empty block; the lines are taken from the project
  ```diagram                        "id: Name | note" for a box, "id -> id: label" for an arrow
"""
import html, re
from pathlib import Path

MAX_BOXES, MAX_NAME, MAX_LABEL = 9, 24, 24
LABELS = {
    'en': {'contents': 'Contents', 'search': 'Search', 'expand': 'Expand all', 'collapse': 'Collapse all', 'theme': 'Theme',
           'nothing': 'Nothing found', 'link': 'Link to this block', 'sources': 'Based on', 'state': 'State of the code',
           'depth': 'Depth', 'reader': 'For'},
    'ru': {'contents': 'Содержание', 'search': 'Поиск', 'expand': 'Развернуть всё', 'collapse': 'Свернуть всё', 'theme': 'Тема',
           'nothing': 'Ничего не найдено', 'link': 'Ссылка на этот блок', 'sources': 'По файлам', 'state': 'Состояние кода',
           'depth': 'Глубина', 'reader': 'Для кого'},
}
esc = html.escape


class Problem(Exception):
    """A mistake in the text of a section, told to its author."""


def inline(text):
    """Code, links, bold and italics of one piece of text; everything else is escaped."""
    kept = []

    def keep(markup):
        kept.append(markup)
        return f'\0{len(kept) - 1}\0'

    def link(m):
        if not re.match(r'https?://|#', m[2]):
            raise Problem(f'a link to {m[2]}: the page is read alone, so name a file as code instead')
        return keep(f'<a href="{esc(m[2])}">') + m[1] + keep('</a>')

    text = re.sub(r'`([^`]+)`', lambda m: keep(f'<code>{esc(m[1])}</code>'), text.replace('\0', ''))
    text = esc(re.sub(r'\[([^\]]+)\]\(([^)\s]+)\)', link, text), quote=False)
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'(?<![\w*])\*(?!\s)([^*]+?)(?<!\s)\*(?![\w*])', r'<em>\1</em>', text)
    return re.sub(r'\0(\d+)\0', lambda m: kept[int(m[1])], text)


def cells(row):
    parts = re.split(r'(?<!\\)\|(?=(?:[^`]*`[^`]*`)*[^`]*$)', row.strip().strip('|'))
    return [inline(c.strip().replace('\\|', '|')) for c in parts]


ITEM = re.compile(r'( *)([-*]|\d+\.) +(.*)')


def lists(lines):
    """Nested lists; a line without a marker goes on with the item above it."""
    items = []
    for line in lines:
        m = ITEM.match(line)
        if m:
            items.append([len(m[1]), m[2][0].isdigit(), m[3]])
        else:
            items[-1][2] += ' ' + line.strip()

    def level(i, indent):
        tag = 'ol' if items[i][1] else 'ul'
        out = [f'<{tag}>']
        while i < len(items) and items[i][0] >= indent:
            out.append(f'<li>{inline(items[i][2])}')
            i += 1
            if i < len(items) and items[i][0] > indent:
                inner, i = level(i, items[i][0])
                out.append(inner)
            out.append('</li>')
        return ''.join(out) + f'</{tag}>', i

    out, i = '', 0
    while i < len(items):
        part, i = level(i, items[i][0])
        out += part
    return out


def markdown(text, snippet):
    """`snippet(path, first, last)` returns the lines of a file of the project."""
    lines, out, i = text.splitlines(), [], 0
    starts = re.compile(r'\s*(```|#{1,6} |> ?|\|)|' + ITEM.pattern)
    while i < len(lines):
        line = lines[i]
        if not line.strip():
            i += 1
        elif line.lstrip().startswith('```'):
            info, body = line.strip()[3:].strip(), []
            i += 1
            while i < len(lines) and lines[i].strip() != '```':
                body.append(lines[i])
                i += 1
            if i == len(lines):
                raise Problem('a code block is not closed')
            i += 1
            code = re.fullmatch(r'code (.+) (\d+)-(\d+)', info)
            if info == 'diagram':
                out.append(diagram(body))
            elif code:
                found = snippet(code[1], int(code[2]), int(code[3]))
                out.append(f'<figure><figcaption>{esc(code[1])}</figcaption><pre><code>{esc(found)}</code></pre></figure>')
            elif info.startswith('code'):
                raise Problem(f'"{info}": write ```code <path> <first>-<last>')
            else:
                out.append('<pre><code>' + esc('\n'.join(body)) + '</code></pre>')
        elif re.match(r'#{1,6} ', line):
            out.append(f'<h4>{inline(line.lstrip("#").strip())}</h4>')
            i += 1
        elif line.lstrip().startswith('|'):
            rows = []
            while i < len(lines) and lines[i].lstrip().startswith('|'):
                rows.append(lines[i])
                i += 1
            if len(rows) < 2 or not re.fullmatch(r'[\s|:-]+', rows[1]):
                raise Problem(f'a table without a line of dashes under its head: {rows[0][:50]}')
            head = ''.join(f'<th scope="col">{c}</th>' for c in cells(rows[0]))
            rest = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in cells(r)) + '</tr>' for r in rows[2:])
            out.append(f'<div class="wide"><table><thead><tr>{head}</tr></thead><tbody>{rest}</tbody></table></div>')
        elif line.lstrip().startswith('>'):
            quote = []
            while i < len(lines) and lines[i].lstrip().startswith('>'):
                quote.append(lines[i].lstrip()[1:].strip())
                i += 1
            out.append(f'<blockquote><p>{inline(" ".join(quote))}</p></blockquote>')
        elif ITEM.match(line):
            block = []
            while i < len(lines) and lines[i].strip() and (ITEM.match(lines[i]) or lines[i].startswith(' ')):
                block.append(lines[i])
                i += 1
            out.append(lists(block))
        else:
            block = [line.strip()]
            i += 1
            while i < len(lines) and lines[i].strip() and not starts.match(lines[i]):
                block.append(lines[i].strip())
                i += 1
            out.append(f'<p>{inline(" ".join(block))}</p>')
    return '\n'.join(out)


# Diagrams: boxes in rows, an arrow goes down one row; longer ones run beside the rows, right down and left up.
BOX_W, BOX_H, GAP_X, GAP_Y, LANE = 200, 54, 36, 76, 24


def parse_diagram(lines):
    title, boxes, arrows = '', {}, []
    for line in filter(None, map(str.strip, lines)):
        arrow = re.fullmatch(r'([\w-]+) *-> *([\w-]+)(?: *: *(.+))?', line)
        box = re.fullmatch(r'([\w-]+) *: *(.+)', line)
        if arrow:
            arrows.append((arrow[1], arrow[2], arrow[3] or ''))
        elif box and box[1] == 'title':
            title = box[2]
        elif box:
            name, _, note = map(str.strip, box[2].partition('|'))
            boxes[box[1]] = (name, note)
        else:
            raise Problem(f'diagram: cannot read "{line}"')
    if not title or not boxes:
        raise Problem('diagram: it needs a "title: ..." and boxes')
    if len(boxes) > MAX_BOXES:
        raise Problem(f'diagram "{title}": {len(boxes)} boxes, at most {MAX_BOXES}; one diagram, one idea')
    for text in (t for box in boxes.values() for t in box):
        if len(text) > MAX_NAME:
            raise Problem(f'diagram "{title}": "{text}" is longer than {MAX_NAME} characters')
    for a, b, label in arrows:
        if a not in boxes or b not in boxes or a == b:
            raise Problem(f'diagram "{title}": arrow {a} -> {b} needs two different boxes of the diagram')
        if len(label) > MAX_LABEL:
            raise Problem(f'diagram "{title}": "{label}" is longer than {MAX_LABEL} characters')
    return title, boxes, arrows


def rows_of(boxes, arrows):
    """The row of each box: under everything that points to it, arrows that close a circle left out."""
    after = {b: [y for x, y, _ in arrows if x == b] for b in boxes}
    state, back = {}, set()

    def visit(b):
        state[b] = 1
        for c in after[b]:
            if state.get(c) == 1:
                back.add((b, c))
            elif c not in state:
                visit(c)
        state[b] = 2

    for b in boxes:
        if b not in state:
            visit(b)
    row = dict.fromkeys(boxes, 0)
    for _ in boxes:
        for a, b, _label in arrows:
            if (a, b) not in back:
                row[b] = max(row[b], row[a] + 1)
    return row


def diagram(lines):
    title, boxes, arrows = parse_diagram(lines)
    row = rows_of(boxes, arrows)
    ranks = [[b for b in boxes if row[b] == r] for r in range(max(row.values()) + 1)]
    for r in range(1, len(ranks)):  # under the average place of what points to it
        def place(b):
            above = [ranks[r - 1].index(a) for a, c, _ in arrows if c == b and row[a] == r - 1]
            return sum(above) / len(above) if above else len(ranks[r - 1])
        ranks[r].sort(key=place)
    long_down = [e for e in arrows if row[e[1]] > row[e[0]] + 1]
    up = [e for e in arrows if row[e[1]] <= row[e[0]]]
    # A label beside a lane needs its own width there.
    left = LANE * (len(up) + 1) + max([0, *(len(e[2]) * 7 for e in up)])
    right = LANE * (len(long_down) + 1) + max([0, *(len(e[2]) * 7 for e in long_down)])
    inner = max(len(r) for r in ranks) * (BOX_W + GAP_X) - GAP_X
    width, height = left + inner + right, len(ranks) * (BOX_H + GAP_Y) - GAP_Y + 2 * 28
    pos = {}
    for r, names in enumerate(ranks):
        start = left + (inner - len(names) * (BOX_W + GAP_X) + GAP_X) / 2
        for i, b in enumerate(names):
            pos[b] = (start + i * (BOX_W + GAP_X), 28 + r * (BOX_H + GAP_Y))

    paths, labels = [], []

    def label(x, y, text, anchor='middle'):
        if text:
            labels.append(f'<text class="label" x="{x:.0f}" y="{y:.0f}" text-anchor="{anchor}">{esc(text)}</text>')

    def shift(b, e, end):
        """Arrows of one box leave and arrive side by side, in the order of their other ends, so that they do not cross."""
        same = [x for x in arrows if x[end] == b and (x in up) == (e in up)]
        same.sort(key=lambda x: width if x in long_down else pos[x[1 - end]][0])
        return (same.index(e) - (len(same) - 1) / 2) * min(26, 150 / len(same)) + (-45 if e in up else 0)

    for e in arrows:
        (ax, ay), (bx, by) = pos[e[0]], pos[e[1]]
        x1, x2 = ax + BOX_W / 2 + shift(e[0], e, 0), bx + BOX_W / 2 + shift(e[1], e, 1)
        if e in up:
            n = up.index(e)
            lane, turn1, turn2 = left - LANE * (n + 1), ay - 10 - n * 4, by + BOX_H + 14 + n * 4
            points = [(x1, ay), (x1, turn1), (lane, turn1), (lane, turn2), (x2, turn2), (x2, by + BOX_H)]
            label(lane - 6, (turn1 + turn2) / 2, e[2], 'end')
        elif e in long_down:
            n = long_down.index(e)
            lane, turn1, turn2 = left + inner + LANE * (n + 1), ay + BOX_H + 10 + n * 4, by - 14 - n * 4
            points = [(x1, ay + BOX_H), (x1, turn1), (lane, turn1), (lane, turn2), (x2, turn2), (x2, by)]
            label(lane + 6, (turn1 + turn2) / 2, e[2], 'start')
        else:
            points = [(x1, ay + BOX_H), (x2, by)]
            # Labels of neighbouring arrows stand at different heights.
            at = (0.35, 0.6)[[x for x in arrows if row[x[0]] == row[e[0]] and x not in up + long_down].index(e) % 2]
            label(x1 + (x2 - x1) * at, ay + BOX_H + GAP_Y * at + 4, e[2])
        paths.append('<path d="M' + ' L'.join(f'{x:.0f} {y:.0f}' for x, y in points) + '"/>')

    shapes = []
    for b, (name, note) in boxes.items():
        x, y = pos[b]
        shapes.append(f'<rect x="{x:.0f}" y="{y:.0f}" width="{BOX_W}" height="{BOX_H}" rx="8"/>'
                      f'<text class="name" x="{x + BOX_W / 2:.0f}" y="{y + (24 if note else 32):.0f}" text-anchor="middle">{esc(name)}</text>'
                      + (f'<text class="note" x="{x + BOX_W / 2:.0f}" y="{y + 42:.0f}" text-anchor="middle">{esc(note)}</text>' if note else ''))
    says = '; '.join(f'{boxes[a][0]} → {boxes[b][0]}' + (f': {t}' if t else '') for a, b, t in arrows)
    says = says or ', '.join(name for name, _ in boxes.values())
    return (f'<figure class="diagram"><figcaption>{esc(title)}</figcaption><div class="wide">'
            f'<svg viewBox="0 0 {width:.0f} {height:.0f}" width="{width:.0f}" role="img" aria-label="{esc(title)}"><desc>{esc(says)}</desc>'
            f'{"".join(paths)}{"".join(shapes)}{"".join(labels)}</svg></div></figure>')


def block(section, snippet, labels):
    """A section and everything inside it: folded, with its title and summary in the head."""
    link = f'<a class="anchor" href="#{esc(section["id"])}" aria-label="{esc(labels["link"])}">#</a>'
    body = markdown(section['body'], snippet) + ''.join(block(s, snippet, labels) for s in section['parts'])
    based = ', '.join(f'<code>{esc(s)}</code>' for s in section['sources'])
    if based:
        body += f'<p class="sources">{esc(labels["sources"])}: {based}</p>'
    return (f'<details id="{esc(section["id"])}"><summary><span class="title">{inline(section["title"])}</span>'
            f'<span class="gist">{inline(section["summary"])}</span></summary><div class="body">{link}{body}</div></details>')


def page(info, sections, snippet, built):
    """The whole HTML document."""
    lang = info.get('language', 'en')
    labels = {**LABELS['en'], **LABELS.get(lang, {}), **info.get('labels', {})}
    facts = [(labels['state'], built), (labels['depth'], info.get('depth')), (labels['reader'], info.get('reader'))]
    values = {
        'lang': esc(lang), 'title': esc(info['title']), 'summary': inline(info['summary']),
        'facts': ''.join(f'<span>{esc(k)}: {esc(v)}</span>' for k, v in facts if v),
        'nav': ''.join(f'<li><a href="#{esc(s["id"])}">{inline(s["title"])}</a></li>' for s in sections),
        'sections': ''.join(block(s, snippet, labels) for s in sections),
        **{f'label_{k}': esc(v) for k, v in labels.items()},
    }
    template = Path(__file__).with_name('page.html').read_text(encoding='utf-8')
    return re.sub(r'\{\{(\w+)\}\}', lambda m: values[m[1]], template)


def plain(document):
    """What a reader of the page sees, as text: a diagram as its list of arrows."""
    text = re.search(r'<main>(.*)</main>', document, re.S)[1]
    text = re.sub(r'<div class="tools".*?</div>|<p id="nothing".*?</p>', '', text, flags=re.S)  # the controls
    text = re.sub(r'<svg.*?<desc>(.*?)</desc>.*?</svg>', r'\n\1\n', text, flags=re.S)
    text = re.sub(r'<a class="anchor".*?</a>', '', text)
    text = re.sub(r'</t[dh]>', ' | ', text)
    text = re.sub(r'<li>', '\n- ', text)
    text = re.sub(r'<details[^>]*><summary>', '\n\n== ', text).replace('</span><span>', '; ')
    text = text.replace('<span class="gist">', ' — ')
    text = re.sub(r'</?(?:p|h\d|pre|tr|div|figure|figcaption|summary|ul|ol|blockquote)\b[^>]*>', '\n', text)
    return re.sub(r'\n\s*\n+', '\n\n', html.unescape(re.sub(r'<[^>]+>', '', text))).strip() + '\n'
