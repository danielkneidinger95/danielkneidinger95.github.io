# danielkneidinger95.github.io

Persönliche Website von Daniel Kneidinger: https://danielkneidinger95.github.io

## Aufbau

| Ordner / Datei | Inhalt |
| --- | --- |
| `_pages/` | Eine Datei pro Seite: Kommentarblock mit Titel und Beschreibung, danach nur der Inhalt von `<main>` |
| `_includes/` | Gemeinsame Teile: `layout.html` (Seitengerüst und `<head>`), `header.html`, `footer.html` und Bausteine wie `contact-band.html` |
| `build.py` | Setzt Seiten und Vorlagen zusammen und schreibt die fertige Website nach `_site/` |
| `style.css`, `site.js`, `img/`, `fonts/`, `AppDaten/`, `AppPrivacyPolicy/` … | Werden unverändert übernommen |
| `.github/workflows/pages.yml` | Baut die Website bei jedem Push auf `main` und veröffentlicht sie auf GitHub Pages |

## Schreiben

- **Zweisprachiger Text:** `[[Deutscher Text || English text]]`, auch in Attributen, z. B. `alt="[[Bild || Picture]]"`.
- **Baustein einfügen:** `<!-- include contact-band.html -->` auf einer eigenen Zeile.
- **Neue Seite:** Datei in `_pages/` anlegen, den Kommentarblock von einer bestehenden Seite übernehmen und in `_includes/header.html` sowie `sitemap.xml` verlinken.

## Lokal ansehen

```bash
python3 build.py
python3 -m http.server -d _site
```

Dann http://localhost:8000 öffnen. `_site/` wird nicht eingecheckt.
