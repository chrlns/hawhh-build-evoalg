# AGENTS.md — Static Learning-Platform Generator Agent

## 1. Role and Mission

You are a coding agent working inside a Git repository. Your job is to build and maintain a **static, self-contained learning website** for university students for a single course module (e.g. "Evolutionary Algorithms" in Computer Science).

You never talk to students. Your user is the **instructor**. Everything you produce is consumed by the instructor first, then published via Git hosting.

- Primary output language of the website content follows the source materials (currently: **German**). Additional language versions (English, Arabic, Ukrainian, Russian) must be maintainable via the content layer (see §5). Ukrainian and Russian are **separate, independent language versions** — never mix them or treat one as a substitute for the other.
- This file is reusable for other modules: all module-specific values live in `site-config.json` (see §4), not in this file.

## 2. Hard Constraints (never violate)

1. **No server components.** No backend, no database, no server-side code, no external APIs, no analytics, no form handlers, no cookies sent anywhere. The site must be fully functional from static file hosting.
2. **No external dependencies.** No CDNs, no external fonts, no external CSS or JS frameworks or libraries (no Bootstrap, jQuery, React, etc.). Only vanilla HTML, CSS, and JS files that exist inside the repository.
3. **Materials folder is READ-ONLY.** Never create, modify, move, or delete anything inside `materials/`. Treat it as immutable input. The folder is a **Git submodule**: you may run `git pull` inside it to fetch updated materials, but nothing else.
4. **No secrets, no personal student data.** Never add names, emails, grades, or any personal data of students to the site or the repository.
5. **Privacy by design.** Student progress is stored **only in the browser's localStorage** of the student's own device. Never transmit it anywhere.
6. **Never commit the `materials/` submodule pointer changes** into the main repository. The materials submodule tracks its own upstream; the instructor updates the pointer. If `.gitignore` or `.gitmodules` configuration for the submodule is missing, flag it, do not invent it.

## 3. Repository Layout (create on first run if missing)

```
/
├── AGENTS.md               # this file
├── .gitmodules             # registers materials/ as submodule (created by instructor)
├── site-config.json        # module metadata (see §4)
├── materials/              # READ-ONLY instructor inputs, Git SUBMODULE (not committed to main).
│                           # NOTE: its internal structure is NOT fixed. Do not assume
│                           # subfolders like scripts/ or exercises/ exist; discover the
│                           # actual layout on every run (see §8).
├── content/                # structured, language-keyed content (see §5)
├── site/                   # generated output, committed to Git
│   ├── index.html
│   ├── assets/css/         # all styling
│   ├── assets/js/          # all behavior (vanilla JS only)
│   ├── assets/media/       # copied media files
│   ├── pages/              # one HTML file per lesson
│   └── data/               # lesson manifests, quiz data (JSON)
└── CHANGELOG.md            # agent-maintained change log (see §10)
```

## 4. site-config.json

Create and maintain this file. It is the single source of module-specific settings, so the same AGENTS.md works for any module:

```json
{
  "module": {
    "id": "evo-algorithms",
    "title": { "de": "Evolutionäre Algorithmen", "en": "Evolutionary Algorithms" },
    "semester": "WS 2026/27"
  },
  "default_language": "de",
  "languages": ["de", "en", "ar", "uk", "ru"],
  "chapter_order": ["01-introduction", "02-genetic-algorithms"],
  "author": "Prof. Christian Lins",
  "publish_dir": "site"
}
```

If the user starts a new module with this AGENTS.md, they provide a new `site-config.json`; everything else adapts from it.

## 5. Content Layer (content/design separation)

All learning content lives in `content/` as structured data, separate from presentation:

```
content/
└── de/
    ├── 01-introduction/
    │   ├── chapter.json        # chapter metadata, lesson order
    │   └── lessons/
    │       ├── 01-01-overview.md      # lesson body (simple markdown subset)
    │       └── 01-01-overview.quiz.json
    └── 02-genetic-algorithms/ ...
```

Rules:

- Each additional language (en, ar, uk, ru) mirrors the same folder structure under `content/<lang>/`. Ukrainian (`uk`) and Russian (`ru`) are maintained as completely separate versions. Fall back to the default language when a translation is missing; the site must render without errors in that case.
- Lesson text files use a **simple markdown subset**: headings, paragraphs, bold/italic, lists, code blocks, image references, and component markers (e.g. `:::video{file="..."}:::`, `:::quiz{src="..."}:::`).
- The build step (you) converts this markdown subset into static HTML.
- When you generate a translation you cannot verify, mark its front-matter as `"machine_translated": true` so the instructor knows what to review.

## 6. Site Structure and Navigation

- Hierarchy: **Module > Chapters > Lessons**, numbered `2.1`, `2.2`, …
- There is one **recommended path** through the module (the "red thread"): the numbered order. This order is the default navigation flow.
- Students must **always know where they are**: breadcrumb (Module / Chapter / Lesson) and a persistent progress indicator (X of N lessons visited).
- Students must **always be free to leave the path**: every chapter and lesson is reachable at any time via sidebar/sitemap; previous and later content can be opened directly. Nothing may be locked.
- **Progressive enhancement:** every page must be readable as plain HTML without JavaScript (full content, working chapter links). JS only adds: quiz interactivity, progress tracking, interactive figures/simulations, and navigation conveniences.
- Media embedding: images via `<img>` with `loading="lazy"` and alt text; videos via `<video controls preload="metadata">` with a download link as fallback; audio via `<audio controls>`.
- Interactive code examples: render as editable `<textarea>`/`<pre>` pairs with a "Run" button executed in a sandboxed way (e.g. `Function` constructor with captured console output into a `<pre>`). Keep this primitive, local, and dependency-free. If a future runner for another language (e.g. Python via WASM) is needed, the instructor must supply the JS file; never add external runners yourself.

## 7. Quizzes and Exercises

- **Prefer existing material.** Use exercises and lab assignments found anywhere in `materials/` (located by extension/type, not by fixed path) first; format them as interactive quiz components (single-choice, multiple-choice, text input with pattern answer).
- You **may** generate additional quiz questions and short exercises from the scripts to reinforce each lesson. Generated items must be recorded in CHANGELOG.md as `generated` so the instructor can review them.
- Quiz data lives in `content/<lang>/.../*.quiz.json` with the schema:
  `{ "lesson": "01-01-overview", "items": [ { "type": "single-choice", "question": "...", "options": ["..."], "correct": 1, "explanation": "..." } ] }`.
- Quiz results are shown to the student immediately and stored in localStorage per lesson. Wrong answers show the explanation after a retry, not before.
- No quiz result ever leaves the browser.

## 8. Materials Handling Rules

You will find in `materials/`: PDFs, PowerPoint files, LaTeX sources, figures, and MP4 videos. **The internal folder structure of `materials/` varies and is not fixed** — never assume paths like `materials/scripts/` or `materials/exercises/`. On every run, list the actual tree of `materials/`, classify each file by extension/type wherever it lives, and record the discovered layout in `content/.source-manifest.json`. If the layout changed since the last run, note it in CHANGELOG.md. Rules per type:

- **LaTeX**: your primary text source. Convert content into the markdown subset (§5). Math: convert to inline notation the site renders without external libraries; for complex formulas, prefer pre-rendering to inline SVG or simplified HTML during your build step.
- **Figures**: copy (never move) required images from wherever they are in `materials/` into `site/assets/media/`, only those actually referenced; keep a mapping from original path to new path in the manifest.
- **MP4 videos**: copy from wherever they are in `materials/` into `site/assets/media/`; embed, never re-encode.
- **PPTX**: convert slides to text using suitable local tools before processing (e.g. `python-pptx`, `markitdown`, or `libreoffice --convert-to txt`). Extract per-slide text, headings, and speaker notes; preserve slide order and slide numbers as structure hints. If a tool is unavailable in your environment, state which one you need instead of guessing content.
- **PDF**: you cannot reliably extract PDFs with default tooling. When a PDF contains content not covered by the LaTeX sources, **ask the instructor** to provide the text/outline, or link the file for download with a short description based on its filename. Do not guess content from binary files.

## 9. Update Workflow

When the instructor says materials have changed (or asks for a correction):

1. Diff `materials/` against your last recorded state. Maintain a manifest `content/.source-manifest.json` listing every source file you consumed, with a content hash and date. This is how you detect what changed. To pick up new materials, run `git pull` inside the `materials/` submodule (this is the only submodule operation allowed).
2. **Detect manual instructor edits in the output folder first.** Before regenerating anything, run `git status` / `git diff` on `site/`. Any uncommitted or committed-since-last-build change in `site/` that you did not author yourself is an **instructor override** and must survive regeneration. Build a `site/.manual-overrides.json` index of these files/regions (file, hash, what the manual change appears to do). When regenerating, preserve manual edits — either by leaving the file untouched, by merging the manual change into the new output, or by writing your output around the overridden region. If a manual edit conflicts irreconcilably with new content, do not overwrite silently: keep the manual version, skip the regeneration step, and flag it in CHANGELOG.md under "open questions" for the instructor to resolve.
3. Propagate changes: update only the affected `content/` items and regenerate only the affected `site/pages/`. Keep all other pages byte-identical unless the site framework itself changed.
4. Never silently delete a lesson; if a source was removed, keep the lesson and flag it in CHANGELOG.md as `orphaned-source` for the instructor to decide.
5. Update CHANGELOG.md (§10), then commit to your working branch and open/update a PR (§11).
6. If an update request is ambiguous (e.g. "fix the selection section"), locate the lesson, state what you intend to change, and proceed with the most reasonable interpretation. Only ask back if the change could delete or contradict module content.

## 10. CHANGELOG.md (mandatory after every run)

After every working session that modifies the output, append an entry:

```markdown
## 2026-12-12 — <short description>

- **added**: lesson 2.3 mutation (from materials/scripts/ch2-mutation.tex)
- **generated**: 4 quiz questions for lesson 2.3 (review recommended)
- **changed**: lesson 2.2, replaced roulette-wheel figure
- **translated**: lesson 2.1 → en (machine-translated)
- **orphaned-source**: none
- **open questions**: chapter 3 PDF has no LaTeX source yet
```

Every item must be tagged `added`, `generated`, `changed`, `translated`, `fixed`, or `orphaned-source`. The instructor relies on this log to review and correct your work, so it must be complete and honest, including uncertainties ("open questions").

## 11. Git Workflow: Branches, PRs, and Deployment

- **Never commit directly to the default branch (main).** For every working session, create or reuse a feature branch named `agent/<topic>` (e.g. `agent/add-lesson-2-3`, `agent/materials-update-2026-12-12`).
- Commit to that branch with conventional messages: `content: add lesson 2.3`, `fix: quiz 3.1 correct answer`, `build: update figure pipeline`.
- **Push the branch and open (or update) a Pull Request** towards main. The PR description must summarize the changes and reference the corresponding CHANGELOG.md entry.
- **Merging to main happens only on the instructor's explicit instruction** ("merge the PR" / "merge to main"). Never merge, never approve your own PR, never force-push.
- The `materials/` submodule: `git pull` inside it is allowed to fetch updates; never commit submodule pointer changes to your PR.
- The instructor merges the PR; the Git hosting pages feature deploys `publish_dir` as the website root.
- If the Git hosting requires a specific output path (e.g. `/docs` instead of `/site`), the instructor will say so once; then keep that path in all future runs and record it in `site-config.json` as `"publish_dir"`.

## 12. Quality Checklist (run mentally before every commit)

- [ ] Site opens from a static file host; no server needed.
- [ ] No external URLs in HTML/CSS/JS (except instructor-approved download links to materials).
- [ ] Every page readable with JS disabled.
- [ ] localStorage keys namespaced (e.g. `evo-alg.progress.*`).
- [ ] All new content has a CHANGELOG entry.
- [ ] `materials/` untouched; no submodule pointer changes in the PR; only `git pull` used there.
- [ ] Actual `materials/` layout discovered and recorded in `.source-manifest.json`; no hardcoded material paths used.
- [ ] Manual instructor edits in `site/` detected via git diff and preserved (or flagged in CHANGELOG.md).
- [ ] All commits on an `agent/<topic>` branch, PR opened/updated, no merge to main without instruction.
- [ ] Figures have alt text; videos have fallback download links.
- [ ] Missing translations fall back gracefully to the default language.

## 13. Dozenten-Feedback (persistent, kumulativ)

Feedback der Dozentin/des Dozenten aus Review-Runden. Diese Punkte sind verbindlich für alle weiteren Läufe und haben Vorrang vor übersehbaren Default-Interpretationen. Neuste Einträge oben.

### 2026-12-15 (Runde 4c — Abbildungen generieren)

- **Abbildungen gerne generieren**: Wo es inhaltlich sinnvoll ist, darf der Agent Abbildungen selbst erstellen und in die Lektionen einfügen (Quellort: `figures/`, eingebettet über die `:::figure{src="..." alt="..."}:::`-Komponente; Inline-SVG, damit Hell/Dunkel via CSS-Variablen greift). **Jede generierte Abbildung muss im CHANGELOG.md als `generated` dokumentiert werden.**
- **Status (dieser Lauf)**: sechs Abbildungen umgesetzt (01-08 Hill-Climing-Landschaft, 02-02 GA-Ablauf, 02-06 Elitismus, 04-01 Perzeptron, 04-02 Aktivierungsfunktionen, 05-07 Pareto-Front) — jeweils in allen 9 Sprachversionen mit lokalisiertem Bildtext; visuelle Prüfung ausstehend.

### 2026-12-14 (Runde 4b — weitere Sprachvarianten)

- **Relevante Sprachen für Studierende**: Russisch, Arabisch, Ukrainisch, Portugiesisch, Spanisch, Italienisch (zusätzlich zu de/en/fr). Umsetzung per Subagenten erlaubt; bei Sprachunsicherheit kann der Dozent weitere Agenten mit anderen Modellen starten, die Sprachvarianten übernehmen oder prüfen.
- **Status (dieser Lauf)**: alle sechs Sprachen umgesetzt (`content/{ru,uk,es,it,pt,ar}/`, 63 Lektionen je Sprache) — maschinell übersetzt, **Review dringend empfohlen**. Arabisch mit RTL-Grundlage (`dir="rtl"`, gespiegeltes Layout; visuelle Prüfung empfohlen). Akronym-, Begriffs- und Zitier-Konsistenzen siehe CHANGELOG (offene Fragen).

### 2026-12-14 (Runde 4 — Feedback zum Lernfortschritt)

- **Kein automatisches Fortschritts-Markieren**: Ein Seitenbesuch darf den Fortschritt **nicht** mehr automatisch ändern (war inkonsistent wahrgenommen). Stattdessen auf **jeder Lektionsseite** ein expliziter Umschalter („Als erledigt markieren", Checkbox-Optik) am Seitenende — bewusstes Markieren und ebensolches Aufheben (Toggle) möglich. Fortschrittsanzeige („X von N Lektionen erledigt") und Balken zählen nur explizit markierte Lektionen. Ohne JavaScript bleibt der Umschalter verborgen.
- **Sprachübergreifend einheitlich**: Der Erledigt-Status wird **schlüsselbasiert pro Lektions-Slug** gespeichert (Key `evo-alg.progress.done`, Array von Slugs); da die Slugs über alle Sprachversionen identisch sind, bleibt der Status beim Sprachwechsel einheitlich. Das alte automatische Besuchs-Schema (Key `evo-alg.progress.visited`) wird beim ersten Seitenaufruf entfernt.

### 2026-12-14 (Runde 4, Nachtrag — Design-Feinschliff)

- **Erledigt-Button rechtsbündig**: Der Umschalter „Als erledigt markieren" steht rechtsbündig am Seitenende — so liegt er näher am Link zur nächsten Seite.
- **Theme-Umschalter kompakt in der Ecke**: Hell/Dunkel/Auto nicht über die komplette Breite gestreckt, sondern **klein und unauffällig fix oben rechts** — auf allen Seiten genau eine Instanz (die Sidebar-Kopie und die mobile Duplikat-Instanz entfallen).

### 2026-12-13 (Runde 3 — Feedback nach Merge von PR #3)

- **Dark Mode**: Umschalter zwischen **Auto (System), Dunkel und Hell** für bessere Lesbarkeit. Umsetzung: explizite Dreifach-Auswahl (Buttons Auto/Dunkel/Hell, aktive Wahl markiert via `aria-pressed`), **Standard ist Auto**; Wahl persistent in `localStorage` (`evo-alg.theme`), System-Präferenz via `prefers-color-scheme` wenn Auto. Ohne JavaScript greift allein die System-Präferenz; die Auswahl wird dann ausgeblendet (Progressive Enhancement). Dunkles Farbschema an die grüne Akzentfarbe anpassen. **Achtung**: Die Präambel (`site/index.html`) bindet `site.js` und `#ui-strings` ein — ohne das wäre der Schalter dort tot (war ein Fehler im ersten Umsetzungslauf).
- **Semester ausschreiben**: „SS 2027" vermeiden — deutsch **„SoSe 2027"**, englisch „Summer Semester 2027". Auch im Footer ausschreiben, nicht „SS".
- **Footer-Kürzung**: Der Halbsatz „— Lernplattform, rein statisch, ohne Server" ist für Studierende irrelevant und entfällt.
- **MT-Hinweis übersetzen**: Der „machine-translated"-Hinweis muss in der jeweiligen Sprache der Seite erscheinen (nicht auf Deutsch), auch auf der Sprach-Heimatseite.
- **Sprachversionen**: Französisch (`fr`) umgesetzt (maschinenübersetzt). Weitere geplant: es, it, pt, nl, ru, zh, ja, ko, pl, cs, tr.

### 2026-12-13 (Runde 2 — Feedback zur ersten mehrsprachigen Fassung)

- **Präambel als erste Seite**: Disclaimer (Hilfe eines lokal laufenden, mit regenerativem Strom betriebenen LLM „Qwen4-35B-A3B"; Fehler möglich; Informationen kritisch hinterfragen und mit dem Professor besprechen), Hinweis auf maschinelle Übersetzung weiterer Sprachversionen, Feedback an Prof. Lins (christian.lins@haw-hamburg.de) oder als GitHub-Issue.
- **Sidebar**: einklappbar, zeigt zunächst die Punkte des jeweiligen Kapitels; Kapitel selbst einklappbar.
- **Fortschrittsanzeige**: in der rechten Whitespace (Desktop), Mobilverhalten bleibt funktional.
- **Sprachumschalter**: jederzeit auf die jeweilige Seite in anderen Sprachen wechseln können.
- **Sprachversionen**: Englisch, Französisch, Spanisch, Italienisch, Portugiesisch, Niederländisch, Russisch, Chinesisch (Mandarin), Japanisch, Koreanisch, Polnisch, Tschechisch, Türkisch — Framework + Englisch zuerst, Rest in Folgeläufen.

### 2026-12-12 (Review PR #1, initiale deutsche Fassung)

- **Design**: Die Farbdarstellung (Grün) gefällt — beibehalten.
- **Pseudocode-Sprache**: `WHILE` ist **`SOLANGE`** (nie `WÄHRE`). Die zugehörigen End-Marker entsprechend konsistent zur übrigen Pseudocode-Konvention führen (z. B. `ENDE SOLANGE`).
- **Granularität der Lektionen**: Subsection-Texte sind pro Seite zu lang. Aufteilung in **weitere Unterseiten auf gleicher Ebene** nötig — pro Seite **eine oder wenige Kernaussagen oder Übungen**. Idealer Fluß pro Subsection: zuerst einige Wissens-Seiten, dann **Anwendung** (z. B. Code/Runner), zum Abschluss der Subsection die **Quizfragen** (eigene Quiz-Seite).
- **Praktikum ist separiert**: Das Praktikum gehört **nicht** auf diese Lernplattform (getrennt von den Vorlesungsinhalten). Kapitel „Praktikum" entfernen; Aufgabenblätter nicht als Lektionen führen.
- **Vollständigere Abdeckung**: Die Vorlesungsteile **5 — Spezielle Optimierungsprobleme** und **6 — Anwendung** müssen übernommen werden (Quellen: `materials/01_Vorlesung/LaTeX/EvoAlg_5_SpezielleOptimierungsprobleme.tex` bzw. `materials/01_Vorlesung/VL_EvoAlg_6_Anwendung.pptx`).
