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
INCLUDE = re.compile(r"[ \t]*<!-- include ([\w.-]+) -->\n")
HEAD_EXTRA = re.compile(r"<!-- head-extra -->\n(.*?)<!-- /head-extra -->\n", re.S)
TEXT_TRANSLATION = re.compile(r"\[\[(.*?) \|\| (.*?)\]\]", re.S)
ATTR_TRANSLATION = re.compile(r'([\w-]+)="\[\[(.*?) \|\| (.*?)\]\]"')
TAG_WITH_TRANSLATION = re.compile(r"<[a-zA-Z][^<>]*?\[\[[^<>]*>")
RELATIVE_LINK = re.compile(r'(href|src)="(?!https?:|mailto:|#|/)([^"]+)"')


def read_include(name):
    return (INCLUDES / name).read_text(encoding="utf-8")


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


def translate_tag(match):
    """alt="[[de || en]]" -> alt="de" data-en-alt="en" data-i18n="alt" (site.js tauscht)."""
    names = []

    def replace(attr):
        names.append(attr.group(1))
        return f'{attr.group(1)}="{attr.group(2)}" data-en-{attr.group(1)}="{attr.group(3)}"'

    tag = ATTR_TRANSLATION.sub(replace, match.group(0))
    return f'{tag[:-1]} data-i18n="{" ".join(names)}">'


def translate(html):
    html = TAG_WITH_TRANSLATION.sub(translate_tag, html)
    return TEXT_TRANSLATION.sub(r'<span lang="de">\1</span><span lang="en">\2</span>', html)


def render_page(path, layout, footer):
    meta, head_extra, content = parse_page(path)
    content = INCLUDE.sub(lambda m: read_include(m.group(1)), content)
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
        html = RELATIVE_LINK.sub(r'\1="/\2"', html)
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
