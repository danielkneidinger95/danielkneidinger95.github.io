#!/usr/bin/env python3
"""Baut die Website aus _pages/ und _includes/ nach _site/.

Aufruf:  python3 build.py
Vorschau: python3 -m http.server -d _site

Jede Seite in _pages/ beginnt mit einem Kommentarblock (Titel, Beschreibung,
Optionen) und enthält danach nur den Inhalt von <main>. Kopfbereich, Header
und Footer kommen aus _includes/.

Wiederkehrende Abschnitte liegen als Bausteine in _includes/ und werden mit
<!-- include name.html --> eingefügt.

Zweisprachiger Text wird als [[Deutsch || English]] geschrieben, auch in
Attributen wie alt="[[Bild || Picture]]". Alle übrigen Dateien im Repo
(CSS, JS, Bilder, App-Datenschutzerklärungen ...) werden unverändert kopiert.
"""
import re
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PAGES = ROOT / "_pages"
INCLUDES = ROOT / "_includes"
OUT = ROOT / "_site"

SITE_URL = "https://danielkneidinger95.github.io"
OG_IMAGE = SITE_URL + "/img/og-image.jpg"
APP_PAGES = {"tankkostentracker.html", "woistdas.html", "parkplatzmerker.html"}
NOT_PUBLISHED = {"_pages", "_includes", "_site", "build.py", "README.md"}

FRONT_MATTER = re.compile(r"\A<!--\n(.*?)\n-->\n", re.S)
HEAD_EXTRA = re.compile(r"<!-- head-extra -->\n(.*?)<!-- /head-extra -->\n", re.S)
TEXT_TRANSLATION = re.compile(r"\[\[([^|\]]*)\|\|([^\]]*)\]\]")
EXTERNAL_PREFIXES = ("http:", "https:", "mailto:", "#", "/")


def split_translation(de, en):
    """[[Deutsch || English]]: je ein Leerzeichen um || gehört zur Schreibweise."""
    return de[:-1] if de.endswith(" ") else de, en[1:] if en.startswith(" ") else en


def attribute_name_before(text):
    """Name des Attributs am Ende von text, z. B. 'alt' bei '<img src="a.png" alt'."""
    start = len(text)
    while start > 0 and (text[start - 1].isalnum() or text[start - 1] in "-_"):
        start -= 1
    return text[start:]


def read_include(name):
    return (INCLUDES / name).read_text(encoding="utf-8")


def expand_includes(content):
    """Ersetzt Zeilen der Form <!-- include name.html --> durch den Baustein."""
    lines = []
    for line in content.splitlines(keepends=True):
        stripped = line.strip()
        if stripped.startswith("<!-- include ") and stripped.endswith(" -->"):
            lines.append(read_include(stripped[len("<!-- include "):-len(" -->")].strip()))
        else:
            lines.append(line)
    return "".join(lines)


def absolute_paths(html):
    """Relative Links auf / beziehen (404-Seite wird unter beliebigen Adressen ausgeliefert)."""
    for attr in ('href="', 'src="'):
        parts = html.split(attr)
        for i in range(1, len(parts)):
            if not parts[i].startswith(EXTERNAL_PREFIXES):
                parts[i] = "/" + parts[i]
        html = attr.join(parts)
    return html


def parse_page(path):
    """Trennt Kommentarblock, optionalen Zusatz für <head> und Inhalt."""
    text = path.read_text(encoding="utf-8")
    match = FRONT_MATTER.match(text)
    if not match:
        raise ValueError(f"{path.name}: Kommentarblock mit Titel fehlt")
    meta = {}
    for line in match.group(1).splitlines():
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip()
    content = text[match.end():]
    head_extra = ""
    extra = HEAD_EXTRA.search(content)
    if extra:
        head_extra = extra.group(1)
        content = content[:extra.start()] + content[extra.end():]
    return meta, head_extra, content


def seo_tags(name, meta):
    if meta.get("noindex") == "true":
        return '  <meta name="robots" content="noindex">\n'
    url = SITE_URL + "/" + ("" if name == "index.html" else name)
    title = meta["title"]
    description = meta["description"]
    return (
        f'  <meta name="description" content="{description}">\n'
        '  <meta property="og:type" content="website">\n'
        f'  <meta property="og:url" content="{url}">\n'
        f'  <meta property="og:title" content="{title}">\n'
        f'  <meta property="og:description" content="{description}">\n'
        f'  <meta property="og:image" content="{OG_IMAGE}">\n'
        '  <meta property="og:image:width" content="1200">\n'
        '  <meta property="og:image:height" content="630">\n'
        '  <meta property="og:locale" content="de_AT">\n'
        '  <meta property="og:locale:alternate" content="en_GB">\n'
        '  <meta name="twitter:card" content="summary_large_image">\n'
        f'  <link rel="canonical" href="{url}">\n'
    )


def render_header(name):
    header = read_include("header.html")
    header = header.replace("{{apps_current}}", " is-current" if name in APP_PAGES else "")
    nav_start = header.index("<nav")
    nav = header[nav_start:].replace(f'href="{name}"', f'href="{name}" aria-current="page"')
    return header[:nav_start] + nav


def translate_attributes(html):
    """alt="[[de || en]]" -> alt="de" data-en-alt="en" (site.js tauscht beim Sprachwechsel)."""
    parts = html.split('="[[')
    for i in range(1, len(parts)):
        value, _, rest = parts[i].partition(']]"')
        de, _, en = value.partition("||")
        de, en = split_translation(de, en)
        name = attribute_name_before(parts[i - 1])
        parts[i] = f'{de}" data-en-{name}="{en}"{rest}'
    return '="'.join(parts)


def translate_text(match):
    de, en = split_translation(match.group(1), match.group(2))
    return f'<span lang="de">{de}</span><span lang="en">{en}</span>'


def translate(html):
    html = translate_attributes(html)
    return TEXT_TRANSLATION.sub(translate_text, html)


def render_page(path, layout, footer):
    meta, head_extra, content = parse_page(path)
    content = expand_includes(content)
    body_class = meta.get("body_class")
    html = layout
    for key, value in (
        ("{{title}}", meta["title"]),
        ("{{title_en}}", meta["title_en"]),
        ("{{seo}}", seo_tags(path.name, meta)),
        ("{{head_extra}}", head_extra),
        ("{{body_attr}}", f' class="{body_class}"' if body_class else ""),
        ("{{header}}", render_header(path.name)),
        ("{{footer}}", footer),
        ("{{content}}", content),
    ):
        html = html.replace(key, value)
    html = translate(html)
    if meta.get("absolute_paths") == "true":
        html = absolute_paths(html)
    leftover = re.search(r"\{\{\w+\}\}|\[\[|\]\]", html)
    if leftover:
        raise ValueError(f"{path.name}: nicht ersetzter Platzhalter {leftover.group(0)}")
    return html


def copy_static_files():
    for entry in ROOT.iterdir():
        if entry.name.startswith(".") or entry.name in NOT_PUBLISHED:
            continue
        target = OUT / entry.name
        if entry.is_dir():
            shutil.copytree(entry, target)
        else:
            shutil.copy2(entry, target)


def main():
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    copy_static_files()
    layout = read_include("layout.html")
    footer = read_include("footer.html")
    pages = sorted(PAGES.glob("*.html"))
    for page in pages:
        (OUT / page.name).write_text(render_page(page, layout, footer), encoding="utf-8")
    print(f"{len(pages)} Seiten nach {OUT.name}/ gebaut")


if __name__ == "__main__":
    main()
