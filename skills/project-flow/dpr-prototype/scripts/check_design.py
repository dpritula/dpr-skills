#!/usr/bin/env python3
"""Checks design rules and prototype screens of /dpr-prototype.

  contrast   each row of the Pairs table reaches its WCAG AA ratio in every theme
  network    no screen loads anything from outside
  links      every relative link and file of a screen exists
  colours    every hex colour in the styles of the screens is in the Colours table

Usage: bash py.sh check_design.py <design.md or draft.md> [<folder of the screens>]
Without a Colours table with values (they have moved to the code) contrast and colours are skipped.
Exit code: 0 clean, 1 errors found, 2 wrong call.
"""
import re, sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

NEED = {"text": 4.5, "large": 3.0, "ui": 3.0}
HEX = re.compile(r"#(?:[0-9a-fA-F]{8}|[0-9a-fA-F]{6}|[0-9a-fA-F]{3,4})(?![\w-])")
DECLARED = re.compile(r":[^;{}]*(?=[;}]|\Z)")  # the value of a declaration, never a selector such as #add
CSS_URL = re.compile(r"""@import\s+["']([^"']+)|url\(\s*["']?([^"')]+)""", re.I)


def rgb(value):
    """Six lower-case digits; an alpha part is dropped."""
    digits = value.lstrip("#").lower()
    return "".join(c * 2 for c in digits[:3]) if len(digits) < 6 else digits[:6]


def luminance(value):
    parts = [int(rgb(value)[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    r, g, b = (p / 12.92 if p <= 0.04045 else ((p + 0.055) / 1.055) ** 2.4 for p in parts)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(one, two):
    low, high = sorted((luminance(one), luminance(two)))
    return (high + 0.05) / (low + 0.05)


def table(text, heading):
    """Rows of the first table under a heading, the header row first."""
    match = re.search(rf"^#+ {heading}[ \t]*$(.*?)(?=^#|\Z)", text, re.M | re.S)
    rows = []
    for line in (match.group(1).splitlines() if match else []):
        if line.strip().startswith("|"):
            cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
            if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                rows.append(cells)
        elif rows:
            break
    return rows


def check_contrast(text):
    errors, rows = [], table(text, "Colours")
    themes, colours = {}, set()
    for row in rows[1:]:
        for title, cell in zip(rows[0][1:], row[1:]):
            if HEX.fullmatch(cell):
                themes.setdefault(title, {})[row[0].lower()] = cell
                colours.add(rgb(cell))
    if not themes:
        return errors, None, 0
    pairs = table(text, "Pairs")[1:]
    if not pairs:
        errors.append("[contrast] no Pairs table: nothing was checked")
    for row in pairs:
        if len(row) < 3 or row[2].lower() not in NEED:
            errors.append(f"[contrast] {' | '.join(row)}: the kind must be one of {', '.join(NEED)}")
            continue
        front, back, kind = (c.lower() for c in row[:3])
        for theme, values in themes.items():
            missing = [name for name in (front, back) if name not in values]
            if missing:
                errors.append(f"[contrast] {theme}: no colour named {', '.join(missing)}")
                continue
            ratio = contrast(values[front], values[back])
            if ratio < NEED[kind]:
                # Cut, not rounded: 4.499 must not be shown as 4.50.
                errors.append(f"[contrast] {theme}: {front} on {back} is {int(ratio * 100) / 100:.2f}, needs {NEED[kind]} ({kind})")
    return errors, colours, len(pairs)


class Screen(HTMLParser):
    """Collects what a page loads, where it links to, and its styles."""
    def __init__(self):
        super().__init__()
        self.loads, self.links, self.css, self.in_style = [], [], [], False

    def handle_starttag(self, tag, attrs):
        attrs = {k: v or "" for k, v in attrs}
        self.in_style = tag == "style"
        self.css += [attrs.get("style", "")] + [f"{k}: {attrs[k]}" for k in ("fill", "stroke", "stop-color") if k in attrs]
        if tag in ("a", "area"):
            self.links.append(attrs.get("href", ""))
        elif tag == "link":
            self.loads.append(attrs.get("href", ""))
        for name in ("src", "poster"):
            self.loads.append(attrs.get(name, ""))
        self.loads += [part.split()[0] for part in attrs.get("srcset", "").split(",") if part.strip()]

    def handle_endtag(self, tag):
        if tag == "style":
            self.in_style = False

    def handle_data(self, data):
        if self.in_style:
            self.css.append(data)


def check_screens(folder, colours):
    errors, files = [], [p for p in sorted(folder.rglob("*")) if p.suffix.lower() in (".html", ".htm", ".css")]
    for path in files:
        name, text = path.relative_to(folder).as_posix(), path.read_text(encoding="utf-8", errors="replace")
        loads, links, css = [], [], text
        if path.suffix.lower() != ".css":
            screen = Screen()
            screen.feed(text)
            loads, links, css = screen.loads, screen.links, ";\n".join(screen.css)
        css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
        loads += [a or b for a, b in CSS_URL.findall(css)]
        for url in filter(None, dict.fromkeys(loads)):
            if re.match(r"(https?:)?//", url.strip(), re.I):
                errors.append(f"{name}: [network] loads {url}")
        for url in filter(None, dict.fromkeys(loads + links)):
            parts = urlsplit(url.strip())
            if parts.scheme or parts.netloc or not parts.path:
                continue
            if not (path.parent / unquote(parts.path)).exists():
                errors.append(f"{name}: [links] {url} does not exist")
        if colours is not None:
            # An SVG reference such as url(#abc) is no colour.
            values = " ".join(DECLARED.findall(re.sub(r"url\([^)]*\)", "", css)))
            unknown = {m.lower() for m in HEX.findall(values) if rgb(m) not in colours}
            errors += [f"{name}: [colours] {value} is not in the Colours table" for value in sorted(unknown)]
    return errors, len(files)


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = sys.argv[1:]
    if not 1 <= len(args) <= 2 or not Path(args[0]).is_file() or len(args) == 2 and not Path(args[1]).is_dir():
        print(__doc__)
        return 2
    errors, colours, pairs = check_contrast(Path(args[0]).read_text(encoding="utf-8-sig"))
    if colours is None:
        print("No colour values in the document: contrast and colours skipped.")
    files = 0
    if len(args) == 2:
        found, files = check_screens(Path(args[1]), colours)
        errors += found
    print("\n".join(errors + [f"{len(errors)} errors; {pairs} pairs and {files} files checked."]))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
