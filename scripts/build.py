#!/usr/bin/env python3
"""Statischer Build für die Lernplattform 'Evolutionäre Algorithmen'.

Wandelt content/<lang>/** (Markdown-Subset + chapter.json + *.quiz.json)
in eine vollständig statische Website unter publish_dir um.
Keine externen Abhängigkeiten, nur Python-Standardbibliothek.

Aufruf:  python3 scripts/build.py   (aus der Repository-Wurzel)
"""
import html
import json
import os
import re
import shutil
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Zuordnung Materialquelle -> Zielpfad unter assets/media (nur referenzierte Dateien)
MEDIA_MAP = {
    "ackley.png": "materials/06_Plots/ackley.png",
    "fletcher_powell.png": "materials/06_Plots/fletcher_powell.png",
}


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, content):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


# ---------------------------------------------------------------------------
# Markdown-Subset -> HTML
# ---------------------------------------------------------------------------

ALLOWED_RAW = ["sub", "sup", "br"]


def _protect(text):
    """Inline-Code und erlaubte Raw-Tags durch Platzhalter ersetzen."""
    tokens = []

    def stash(m):
        tokens.append(m.group(0))
        return f"\x00{len(tokens) - 1}\x00"

    # Inline-Code zuerst (darin nichts interpretieren)
    text = re.sub(r"`[^`]*`", stash, text)
    for tag in ALLOWED_RAW:
        text = re.sub(rf"</?{tag}\s*/?>", stash, text)
    return text, tokens


def _restore(text, tokens):
    def unstash(m):
        raw = tokens[int(m.group(1))]
        if raw.startswith("`"):
            return "<code>" + html.escape(raw[1:-1]) + "</code>"
        return raw

    return re.sub(r"\x00(\d+)\x00", unstash, text)


def inline(text):
    """Inline-Markdown: **fett**, *kursiv*, `code`, Bilder, Links, rohe Tags."""
    text, tokens = _protect(text)
    text = html.escape(text, quote=False)
    # Bilder: ![alt](quelle)
    text = re.sub(
        r"!\[([^\]]*)\]\(([^)\s]+)\)",
        lambda m: '<img src="%s" alt="%s" loading="lazy">' % (m.group(2), html.escape(m.group(1), quote=True)),
        text,
    )
    # Links: [text](ziel) — nur relative Ziele erlaubt
    def link(m):
        target = m.group(2)
        if target.startswith(("http://", "https://", "//")):
            raise ValueError(f"Externe Links sind nicht erlaubt: {target}")
        return f'<a href="{target}">{m.group(1)}</a>'

    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"\*([^*]+)\*", r"<em>\1</em>", text)
    return _restore(text, tokens)


def parse_attrs(s):
    return dict(re.findall(r'(\w+)="([^"]*)"', s))


def convert(markdown):
    lines = markdown.split("\n")
    out = []
    i = 0
    n = len(lines)
    while i < n:
        line = lines[i]
        stripped = line.strip()

        # Komponenten :::name{attrs} ... :::
        m = re.match(r"^:::(\w+)(?:\{([^}]*)\})?\s*$", stripped)
        if m:
            name, attrs = m.group(1), parse_attrs(m.group(2) or "")
            body = []
            i += 1
            while i < n and lines[i].strip() != ":::":
                body.append(lines[i])
                i += 1
            i += 1  # ::: verbrauchen
            out.append(component(name, attrs, "\n".join(body)))
            continue

        # Code-Blöcke
        if stripped.startswith("```"):
            i += 1
            code = []
            while i < n and not lines[i].strip().startswith("```"):
                code.append(html.escape(lines[i], quote=False))
                i += 1
            i += 1
            out.append("<pre><code>" + "\n".join(code) + "</code></pre>")
            continue

        # Überschriften
        m = re.match(r"^(#{2,4})\s+(.*)$", stripped)
        if m:
            level = len(m.group(1))
            out.append(f"<h{level}>{inline(m.group(2))}</h{level}>")
            i += 1
            continue

        # Horizontale Linie
        if stripped == "---":
            out.append("<hr>")
            i += 1
            continue

        # Tabellen
        if stripped.startswith("|") and i + 1 < n and re.match(r"^\|[\s:|-]+\|$", lines[i + 1].strip()):
            header = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            t = ["<table>", "<thead><tr>"]
            t += [f"<th>{inline(c)}</th>" for c in header]
            t.append("</tr></thead><tbody>")
            for row in rows:
                t.append("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in row) + "</tr>")
            t.append("</tbody></table>")
            out.append("".join(t))
            continue

        # Listen (eine Ebene)
        if re.match(r"^[-*]\s+", stripped):
            items = []
            while i < n and re.match(r"^[-*]\s+", lines[i].strip()):
                items.append("<li>" + inline(re.sub(r"^[-*]\s+", "", lines[i].strip())) + "</li>")
                i += 1
            out.append("<ul>" + "".join(items) + "</ul>")
            continue
        if re.match(r"^\d+[.)]\s+", stripped):
            items = []
            while i < n and re.match(r"^\d+[.)]\s+", lines[i].strip()):
                items.append("<li>" + inline(re.sub(r"^\d+[.)]\s+", "", lines[i].strip())) + "</li>")
                i += 1
            out.append("<ol>" + "".join(items) + "</ol>")
            continue

        # Leerraum
        if not stripped:
            i += 1
            continue

        # Absatz
        para = [stripped]
        i += 1
        while i < n and lines[i].strip() and not re.match(
            r"^(#{2,4}\s|```|:::|\||[-*]\s|\d+[.)]\s|---$)", lines[i].strip()
        ):
            para.append(lines[i].strip())
            i += 1
        out.append("<p>" + inline(" ".join(para)) + "</p>")
    return "\n".join(out)


def component(name, attrs, body):
    if name == "note":
        title = html.escape(attrs.get("title", "Hinweis"), quote=False)
        return (
            f'<aside class="note"><p class="note-title">{title}</p>'
            + convert(body)
            + "</aside>"
        )
    if name == "runnable":
        lang = attrs.get("lang", "js")
        code = body.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
        return (
            f'<div class="runnable" data-lang="{html.escape(lang, quote=True)}">'
            '<p class="runnable-hint">Code bearbeiten und ausführen (läuft lokal im Browser, ohne JavaScript bleibt der Code als Text sichtbar):</p>'
            f'<textarea class="runnable-input" spellcheck="false" rows="12">{code}</textarea>'
            '<p><button type="button" class="runnable-run">Ausführen</button></p>'
            '<pre class="runnable-output" aria-live="polite"></pre>'
            "</div>"
        )
    if name == "video":
        src = attrs.get("file", "")
        caption = html.escape(attrs.get("caption", ""), quote=False)
        return (
            f'<figure class="video"><video controls preload="metadata" src="{html.escape(src, quote=True)}"></video>'
            f'<figcaption>{caption} <a href="{html.escape(src, quote=True)}">Video herunterladen</a></figcaption></figure>'
        )
    if name == "quiz":
        return f'<!--QUIZ:{html.escape(attrs.get("src", ""), quote=True)}-->'
    raise ValueError(f"Unbekannte Komponente: {name}")


# ---------------------------------------------------------------------------
# Quiz
# ---------------------------------------------------------------------------


def render_quiz(quiz, slug):
    """Statisches, ohne JS nutzbares Quiz-Markup; JS verbessert es."""
    items_html = []
    for idx, item in enumerate(quiz["items"]):
        parts = [f'<li class="quiz-item" data-index="{idx}">']
        parts.append(f'<p class="quiz-question">{inline(item["question"])}</p>')
        itype = item["type"]
        if itype in ("single-choice", "multiple-choice"):
            multiple = itype == "multiple-choice"
            input_type = "checkbox" if multiple else "radio"
            parts.append('<ul class="quiz-options">')
            for oi, opt in enumerate(item["options"]):
                parts.append(
                    f'<li><label><input type="{input_type}" name="q{slug}-{idx}" value="{oi}">'
                    f"{inline(opt)}</label></li>"
                )
            parts.append("</ul>")
        elif itype == "text":
            parts.append(
                f'<p><label>Ihre Antwort: <input type="text" class="quiz-text" '
                f'data-pattern="{html.escape(item.get("answer_pattern", ""), quote=True)}"></label></p>'
            )
        else:
            raise ValueError(f"Unbekannter Quiz-Typ: {itype}")
        parts.append('<p><button type="button" class="quiz-check">Prüfen</button></p>')
        # Lösung + Erklärung: ohne JS sichtbar (details), mit JS verwaltet der Quiz-Code
        if itype == "text":
            correct_txt = item.get("answer_pattern", "")
        else:
            correct = item["correct"]
            if isinstance(correct, list):
                correct_txt = ", ".join(item["options"][c] for c in correct)
            else:
                correct_txt = item["options"][correct]
        parts.append(
            '<details class="quiz-solution"><summary>Lösung &amp; Erklärung</summary>'
            f'<p class="quiz-correct"><strong>Richtig:</strong> {html.escape(correct_txt, quote=False)}</p>'
            f'<p class="quiz-explanation">{inline(item.get("explanation", ""))}</p>'
            "</details>"
        )
        parts.append("</li>")
        items_html.append("".join(parts))

    # Im <script>-Element ist Inhalt Rohtext: keine Entities, nur "</"-Folgen escapen
    quiz_json = json.dumps(quiz, ensure_ascii=False).replace("</", "<\\/")
    return (
        f'<section class="quiz" data-quiz="{html.escape(slug, quote=True)}">'
        "<h2>Überprüfe dein Verständnis</h2>"
        f'<script type="application/json" class="quiz-data">{quiz_json}</script>'
        '<noscript><p class="quiz-noscript">JavaScript ist deaktiviert: Die Lösungen sind unten direkt einsehbar. '
        "Fortschritt und sofortige Rückmeldung werden ohne JavaScript nicht gespeichert.</p></noscript>"
        '<div class="quiz-score" hidden></div>'
        '<ol class="quiz-list">' + "".join(items_html) + "</ol>"
        "</section>"
    )


# ---------------------------------------------------------------------------
# Seiten
# ---------------------------------------------------------------------------

PAGE_TEMPLATE = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — {module_title}</title>
<meta name="description" content="{description}">
<link rel="stylesheet" href="{root}assets/css/style.css">
<script id="manifest-data" type="application/json">{manifest}</script>
<script src="{root}assets/js/site.js" defer></script>
</head>
<body>
<a class="skip-link" href="#inhalt">Zum Inhalt springen</a>
<button type="button" class="nav-toggle" aria-label="Navigation ein-/ausblenden">☰</button>
<div class="layout">
<nav class="sidebar" aria-label="Kapitelnavigation">
<p class="sidebar-module"><a href="{root}index.html">{module_title}</a><br><span class="sidebar-semester">{semester}</span></p>
<p class="progress-indicator" data-progress>– von – Lektionen besucht</p>
{sidebar}
</nav>
<main class="content" id="inhalt">
<nav class="breadcrumb" aria-label="Brotkrumen">{breadcrumb}</nav>
<article>
<h1>{title}</h1>
{body}
</article>
<nav class="pager" aria-label="Vor/Zurück">{pager}</nav>
<footer class="page-footer">
<p>{module_title} · {semester} · {author} — Lernplattform, rein statisch, ohne Server.</p>
</footer>
</main>
</div>
</body>
</html>
"""

INDEX_TEMPLATE = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{module_title} — {semester}</title>
<meta name="description" content="Statische Lernplattform zum Modul {module_title} ({semester}).">
<link rel="stylesheet" href="assets/css/style.css">
<script id="manifest-data" type="application/json">{manifest}</script>
<script src="assets/js/site.js" defer></script>
</head>
<body>
<div class="layout">
<nav class="sidebar" aria-label="Kapitelnavigation">
<p class="sidebar-module"><a href="index.html">{module_title}</a><br><span class="sidebar-semester">{semester}</span></p>
<p class="progress-indicator" data-progress>– von – Lektionen besucht</p>
{sidebar}
</nav>
<main class="content" id="inhalt">
<h1>{module_title}</h1>
<p class="lead">{intro}</p>
{chapters}
<footer class="page-footer">
<p>{module_title} · {semester} · {author} — Lernplattform, rein statisch, ohne Server.</p>
</footer>
</main>
</div>
</body>
</html>
"""


def build():
    config = json.loads(read(os.path.join(ROOT, "site-config.json")))
    site_dir = os.path.join(ROOT, config.get("publish_dir", "site"))
    lang = config["default_language"]
    content_root = os.path.join(ROOT, "content", lang)

    chapters = []
    for ch_id in config["chapter_order"]:
        chapter = json.loads(read(os.path.join(content_root, ch_id, "chapter.json")))
        chapters.append(chapter)

    # Flache Listen für Navigation/Progress
    flat = []
    for ci, ch in enumerate(chapters, start=1):
        for li, lesson in enumerate(ch["lessons"], start=1):
            flat.append(
                {
                    "chapter": ci,
                    "chapter_id": ch["id"],
                    "chapter_title": ch["title"],
                    "number": f"{ci}.{li}",
                    "slug": lesson["slug"],
                    "title": lesson["title"],
                }
            )

    manifest = {
        "module": config["module"],
        "language": lang,
        "chapters": [
            {
                "id": ch["id"],
                "title": ch["title"],
                "lessons": [l["slug"] for l in ch["lessons"]],
            }
            for ch in chapters
        ],
        "lessons": flat,
    }
    manifest_json = json.dumps(manifest, ensure_ascii=False)
    total = len(flat)

    # Medien kopieren (nur referenzierte)
    all_md = {}
    for ch in chapters:
        for lesson in ch["lessons"]:
            md_path = os.path.join(content_root, ch["id"], "lessons", lesson["slug"] + ".md")
            all_md[lesson["slug"]] = read(md_path)
    referenced = set()
    for md in all_md.values():
        referenced.update(re.findall(r"\.\./assets/media/([\w.\-]+)", md))
    os.makedirs(os.path.join(site_dir, "assets", "media"), exist_ok=True)
    copied = {}
    for name in sorted(referenced):
        if name not in MEDIA_MAP:
            raise SystemExit(f"Medienreferenz ohne Quelle in MEDIA_MAP: {name}")
        src = os.path.join(ROOT, MEDIA_MAP[name])
        if not os.path.exists(src):
            raise SystemExit(f"Quelldatei fehlt: {src}")
        shutil.copyfile(src, os.path.join(site_dir, "assets", "media", name))
        copied[name] = MEDIA_MAP[name]
    # Nicht mehr referenzierte Medien entfernen (z. B. nach Kapitel-Entfernung)
    media_dir = os.path.join(site_dir, "assets", "media")
    for existing in os.listdir(media_dir):
        if existing not in referenced:
            os.remove(os.path.join(media_dir, existing))

    # Framework-Dateien
    os.makedirs(os.path.join(site_dir, "assets", "css"), exist_ok=True)
    os.makedirs(os.path.join(site_dir, "assets", "js"), exist_ok=True)
    shutil.copyfile(os.path.join(ROOT, "scripts", "site", "style.css"),
                    os.path.join(site_dir, "assets", "css", "style.css"))
    shutil.copyfile(os.path.join(ROOT, "scripts", "site", "site.js"),
                    os.path.join(site_dir, "assets", "js", "site.js"))

    # Manifest + Quizdaten
    write(os.path.join(site_dir, "data", "manifest.json"), json.dumps(manifest, ensure_ascii=False, indent=2))
    os.makedirs(os.path.join(site_dir, "data", "quiz"), exist_ok=True)

    def sidebar_html(active_slug=None, prefix="../"):
        parts = []
        for ci, ch in enumerate(chapters, start=1):
            parts.append(f'<p class="sidebar-chapter"><a href="#kap-{ch["id"]}">{ci}. {html.escape(ch["title"], quote=False)}</a></p>')
            parts.append(f'<ul class="sidebar-lessons" id="kap-{ch["id"]}">')
            for li, lesson in enumerate(ch["lessons"], start=1):
                cls = ' class="active"' if lesson["slug"] == active_slug else ""
                parts.append(
                    f'<li{cls}><a href="{prefix}pages/{lesson["slug"]}.html">{ci}.{li} {html.escape(lesson["title"], quote=False)}</a></li>'
                )
            parts.append("</ul>")
        return "\n".join(parts)

    # Seiten erzeugen
    os.makedirs(os.path.join(site_dir, "pages"), exist_ok=True)
    for pos, entry in enumerate(flat):
        ch = next(c for c in chapters if c["id"] == entry["chapter_id"])
        md = all_md[entry["slug"]]
        body = convert(md)

        # Quiz-Einbindung
        quiz_path = os.path.join(content_root, ch["id"], "lessons", entry["slug"] + ".quiz.json")
        if os.path.exists(quiz_path):
            quiz = json.loads(read(quiz_path))
            write(os.path.join(site_dir, "data", "quiz", entry["slug"] + ".json"),
                  json.dumps(quiz, ensure_ascii=False, indent=2))
            body = body.replace(
                f'<!--QUIZ:{html.escape(entry["slug"] + ".quiz.json", quote=True)}-->',
                render_quiz(quiz, entry["slug"]),
            )
            body = re.sub(r"<!--QUIZ:[^>]*-->", "", body)  # Namensabweichungen absichern

        breadcrumb = (
            f'<a href="../index.html">{html.escape(config["module"]["title"][lang], quote=False)}</a> '
            f'<span aria-hidden="true">›</span> {entry["chapter_title"]} '
            f'<span aria-hidden="true">›</span> <span aria-current="page">{entry["number"]} {html.escape(entry["title"], quote=False)}</span>'
        )

        pager = []
        if pos > 0:
            p = flat[pos - 1]
            pager.append(f'<a class="pager-prev" href="{p["slug"]}.html">← {p["number"]} {html.escape(p["title"], quote=False)}</a>')
        if pos < total - 1:
            nx = flat[pos + 1]
            pager.append(f'<a class="pager-next" href="{nx["slug"]}.html">{nx["number"]} {html.escape(nx["title"], quote=False)} →</a>')

        page = PAGE_TEMPLATE.format(
            title=html.escape(f'{entry["number"]} {entry["title"]}', quote=False),
            module_title=html.escape(config["module"]["title"][lang], quote=False),
            semester=html.escape(config["module"]["semester"], quote=False),
            author=html.escape(config["author"], quote=False),
            description=html.escape(ch.get("description", ""), quote=False),
            root="../",
            manifest=manifest_json,
            sidebar=sidebar_html(entry["slug"], prefix="../"),
            breadcrumb=breadcrumb,
            body=body,
            pager="".join(pager),
        )
        write(os.path.join(site_dir, "pages", entry["slug"] + ".html"), page)

    # Veraltete Seiten und Quizdaten entfernen (Strukturänderungen)
    current = {entry["slug"] for entry in flat}
    for name in os.listdir(os.path.join(site_dir, "pages")):
        if name.endswith(".html") and name[:-5] not in current:
            os.remove(os.path.join(site_dir, "pages", name))
    quiz_dir = os.path.join(site_dir, "data", "quiz")
    if os.path.isdir(quiz_dir):
        for name in os.listdir(quiz_dir):
            if name.endswith(".json") and name[:-5] not in current:
                os.remove(os.path.join(quiz_dir, name))

    # Indexseite
    chapter_cards = []
    for ci, ch in enumerate(chapters, start=1):
        items = []
        for li, lesson in enumerate(ch["lessons"], start=1):
            items.append(
                f'<li><a href="pages/{lesson["slug"]}.html">{ci}.{li} {html.escape(lesson["title"], quote=False)}</a></li>'
            )
        chapter_cards.append(
            f'<section class="chapter-card"><h2>{ci}. {html.escape(ch["title"], quote=False)}</h2>'
            f'<p>{html.escape(ch.get("description", ""), quote=False)}</p>'
            f'<ul>{" ".join(items)}</ul></section>'
        )
    intro = (
        "Evolutionäre Algorithmen sind eine faszinierende Klasse von naturinspirierten Optimierungsverfahren, "
        "die sich an der biologischen Evolution orientieren. Diese Plattform führt durch die "
        "Grundprinzipien, die klassischen Varianten, spezielle Optimierungsprobleme und die Anwendung zum Modul."
    )
    index = INDEX_TEMPLATE.format(
        module_title=html.escape(config["module"]["title"][lang], quote=False),
        semester=html.escape(config["module"]["semester"], quote=False),
        author=html.escape(config["author"], quote=False),
        manifest=manifest_json,
        sidebar=sidebar_html(prefix=""),
        intro=intro,
        chapters=" ".join(chapter_cards),
    )
    write(os.path.join(site_dir, "index.html"), index)

    # Build-Bericht
    print(f"Build abgeschlossen: {total} Lektionen, {len(chapters)} Kapitel.")
    print("Kopierte Medien: " + (", ".join(f"{k} <- {v}" for k, v in copied.items()) or "keine"))


if __name__ == "__main__":
    build()