# Changelog

Agent-geführtes Änderungsprotokoll der Lernplattform. Alle Einträge sind mit
`added`, `generated`, `changed`, `translated`, `fixed` oder `orphaned-source` getaggt.

## 2026-12-15 — Sechs generierte Abbildungen (Inline-SVG) in alle Sprachversionen

Auf Anweisung des Dozenten („wo es sinnvoll ist, kannst du auch Abbildungen generieren und einfügen") wurden sechs konzeptionelle Abbildungen eigenständig erzeugt und in alle 9 Sprachversionen eingesetzt.

- **generated**: sechs SVG-Abbildungen in `figures/` (vom Projekt selbst erzeugt, **Review empfohlen** — handcodierte Koordinaten, in dieser Umgebung nicht im Browser gerendert):
  - `hillclimbing-lokale-optima.svg` → Lektion 01-08 (Fitnesstlandschaft: Hill Climbing bleibt im lokalen Optimum stecken)
  - `ga-ablauf.svg` → Lektion 02-02 (Flussdiagramm des GA: Initialisierung → Fitness → Selektion → Rekombination → Mutation → Abbruchkriterium)
  - `elitismus.svg` → Lektion 02-06 (Elitenindividuum geht unverändert in die nächste Generation über)
  - `perzeptron.svg` → Lektion 04-01 (Eingänge, Gewichte, Bias, Σ, Aktivierungsfunktion f)
  - `aktivierungsfunktionen.svg` → Lektion 04-02 (Sigmoid, tanh, ReLU im Vergleich)
  - `pareto-front.svg` → Lektion 05-07 (nicht dominierte vs. dominierte Lösungen; folgt der Konvention der Lektion: höhere Fitness = besser, ≥ dominiert)
- **added**: neue Markdown-Komponente `:::figure{src="..." alt="..."}:::` in `scripts/build.py` — bettet die SVG-Dateien aus `figures/` **inline** ein (keine Mediendatei, keine externen Abhängigkeiten); die Grafiken färben sich via CSS-Variablen (`--accent`, `--text`, `--muted`, …) automatisch an Hell/Dunkel an. Jeder Einbindung `role="img"` + `aria-label` (aus `alt`) plus sichtbares `<figcaption>` (lokalisierter Bildtext). Build bricht bei fehlender SVG-Datei ab.
- **changed**: Bildunterschriften und `aria-label` sind pro Sprache übersetzt (9 × 6); Beschriftungen **innerhalb** der Grafiken sind englisch (fachliche Termini, konsistent zur Konvention englischer Code-Bezeichner).
- **changed**: CSS-Klasse `.gen-figure` (Zentrierung, responsive Skalierung, gedeckte Bildunterschrift); Verifikationsskript ignoriert jetzt HTML-Kommentare (für Studierende unsichtbar).
- **orphaned-source**: keine.
- **open questions**:
  - Visuelle Prüfung der sechs Abbildungen empfohlen (Layout, Farbwirkung im Dark Mode, RTL-Darstellung der arabischen Fassung).
  - Weitere Abbildungen sind vorbereitet anschließbar: neue SVG nach `figures/` legen, `:::figure{…}:::` in die Lektionsseiten der Sprachbäume einfügen.

## 2026-12-15 — Material-Regression aufgehellt: 05-10-Korrektur per Fast-forward nachgezogen

Anfrage des Dozenten: Die 05-10-Korrektur sei im Material behoben. Richtiggestellt — sie war nie verloren.

- **fixed**: Der lokale `materials/`-Submodul-Checkout stand auf dem alten Commit `5945dd0` („Initial import"); der Fix `d4802e2` („Fehler in EvoAlg_5 in einer Notiz behoben") war im Remote-Verlauf vorhanden, wurde aber nicht nachgezogen. Per Fast-forward auf `origin/main` (`d4802e2`) aktualisiert (einziger erlaubter Submodul-Vorgang: `git pull`). Die tex-Datei enthält jetzt „…um bestimmte Konvergenz zu fördern" (Zeile 722).
- **changed**: `content/.source-manifest.json` — `consumed`-Datum und Notiz des EvoAlg_5-Eintrags aktualisiert; `notes`-Feld korrigiert (kein Datenverlust, nur veralteter Checkout). Der Manifest-Hash passte bereits (er verweist auf die korrigierte Fassung).
- **changed**: Verifikation: Alle 9 Sprachfassungen von Lektion 05-10 enthalten die korrigierte Passage („fördern" / „promote" / „favoriser" / „fomentar" / „promuovere" / „promover" / „способствовать" (ru) / „сприяти" (uk) / „تعزيز") — keine Site-Änderungen nötig.
- **orphaned-source**: keine.

## 2026-12-14 — Sechs neue Sprachvarianten: Russisch, Ukrainisch, Spanisch, Italienisch, Portugiesisch, Arabisch

Umsetzung des Feedbacks aus AGENTS.md §13 (weitere Sprachvarianten). Die Plattform hat jetzt
neben de/en/fr zusätzlich **ru, uk, es, it, pt, ar** — insgesamt 9 Sprachen × 63 Lektionen.

- **translated**: **Sechs vollständige Sprachversionen** (`content/ru/`, `content/uk/`, `content/es/`, `content/it/`, `content/pt/`, `content/ar/`) — je 6 Kapitel, 63 Lektionen, 6 Kapitel-Quizze. Erzeugt von Sprach-Subagenten, **maschinenübersetzt** (`machine_translated: true` throughout) — **Review dringend empfohlen**; der Dozent kann dafür weitere Agenten mit anderen Modellen starten. Ukrainisch und Russisch wurden als strikt getrennte Versionen erzeugt (Indikatorbuchstaben і ї є ґ vs. ё ы ъ э werden maschinell gegengeprüft).
- **added**: **RTL-Unterstützung für Arabisch**: `dir="rtl"` auf allen ar-Seiten, gespiegeltes Layout (Sidebar-Rand, Navigations-/Theme-Schalter-Ecken, Notiz-Rahmen, Pager, Sprach-„Alle“-Link, Skip-Link); Code-Blöcke (`pre`, `.runnable-input`) bleiben bewusst LTR. **Visuelle Prüfung der arabischen Fassung empfohlen.**
- **added**: UI-Texte (UI_STRINGS) für alle sechs Sprachen lokalisiert; Sprachumschalter und Präambel-Sprachkarten listen jetzt 9 Sprachen; `site-config.json` um die sechs Sprachen erweitert (Titel + Semester pro Sprache).
- **fixed**: Startseite (Intro-Absatz) der sechs neuen Sprachen war deutsch — jetzt jeweils lokalisiert (`INTROS` in `scripts/build.py`).
- **fixed**: Lektion 01-10 (deutsch): „Hieran können Sie ihn direkt im Browser aus" → „Hier können Sie ihn direkt im Browser ausprobieren:" (en/fr waren bereits korrekt).
- **generated**: `answer_pattern` für Text-Eingabe-Fragen erweitert, damit muttersprachliche Antworten akzeptiert werden (z. B. „популяция", „población", „popolazione", „المجتمع"; Elitismus-Fragen akzeptieren jetzt auch die Landessprache). Review der Regex-Muster empfohlen.
- **changed**: Verifikationsskript sprachbewusst erweitert (Schriftsysteme, uk/ru-Trennung, RTL, Theme-Schalter, Quiz-Schema) — aktueller Stand: **0 Fehler** über alle 9 Sprachen.
- **orphaned-source**: keine.
- **open questions**:
  - ~~Material-Regression~~ **aufgeklärt (2026-12-15)**: Die 05-10-Korrektur war im Material-Remote nie verloren — der lokale Submodul-Checkout stand nur noch auf dem alten Commit. Siehe Eintrag vom 2026-12-15.
  - Akronym-Lokalisierung uneinheitlich: pt/it KNN→RNA, es KNN→ARN; uk KNN→ШНМ; DEA/NEA→AFD/AFN (es), ДСА/НДСА (uk); GA→AG (es), EA→AE (es). Review gewünscht.
  - „Krippentod"-Wortlaut variiert je Sprache (pt „Morte da ninhada", it „Morte alla nascita", es „Muerte en la cuna", uk „Смертність немовлят", ru „Смерть в колыбели", ar „موت المهد") — Fachbegriff-Konsistenz prüfen.
  - NFL-Zitat (Kapitel 1): ru/uk übersetzt, es/pt/ar englisch belassen — uneinheitlich.
  - uk hat Pseudocode-Funktionsnamen übersetzt (Steigung→Підйом u. a.), ru teils belassen — Konsistenz prüfen.
  - Platzhalter-Lektionen („Arbeitsstand des Skripts"): 03-03, 04-03, 04-04, 04-07; 04-04/04-05 sind nahezu Duplikate; 06-12 ist dünn (nur Bildfolien); 01-06 enthält „(folgt)"-Zeilen in der Tabelle; `chapter.json` von Kapitel 04 verweist auf `06_neuro.tex`.
  - Personennamen in ru/uk wurden transliteriert — Schreibung prüfen.

## 2026-12-14 — Design-Feinschliff: Erledigt-Button rechtsbündig, Theme-Umschalter kompakt

- **changed**: Der Umschalter „Als erledigt markieren" steht jetzt rechtsbündig unterhalb des Lektionsinhalts — näher am Pager-Link zur nächsten Seite.
- **changed**: Theme-Umschalter (Auto/Dunkel/Hell) kompakt und unauffällig: fixe Ecke oben rechts auf allen Seiten (Lektions-, Kurs-, Präambel-Seiten), Buttons ohne Dehnung (natürliche Breite, kleinere Schrift). Die bisherige Sidebar-Kopie und die mobile Duplikat-Instanz entfallen — pro Seite gibt es genau einen Schalter. Die Fortschritts-Rail (Desktop) bekommt zusätzlichen Kopfabstand, damit der fixierte Schalter ihren Titel nicht überdeckt.
- **orphaned-source**: keine.

## 2026-12-14 — Explizite Erledigt-Markierung statt automatischem Fortschritts-Tracking

Umsetzung der Feedback-Punkte aus AGENTS.md §13 (Runde 4).

- **changed**: **Lernfortschritt jetzt explizit**: Ein Seitenbesuch markiert mehr nicht (altes Schema war inkonsistent wahrgenommen). Statt dessen pro Lektionsseite ein Umschalter „Als erledigt markieren" (Checkbox-Optik, am Seitenende unterhalb des Inhalts), der bewusst gesetzt **und wieder aufgehoben** werden kann. Sidebar-Anzeige und Fortschrittsbalken zeigen jetzt „X von N Lektionen erledigt" und zählen nur explizit markierte Lektionen. Alle UI-Texte in de/en/fr lokalisiert. Ohne JavaScript bleibt der Umschalter verborgen (Progressive Enhancement — die Markierung ließe sich sonst nicht speichern).
- **changed**: **Sprachübergreifend einheitlicher Status**: Speicherung schlüsselbasiert pro Lektions-Slug unter `evo-alg.progress.done` (Array); die Slugs sind über alle Sprachversionen identisch, daher bleibt der Erledigt-Status beim Sprachwechsel erhalten. Das alte Automatik-Schema `evo-alg.progress.visited` wird beim ersten Aufruf einer Seite automatisch entfernt.
- **orphaned-source**: keine.

## 2026-12-13 — Korrektur 05-10 (Material-Update) + Theme-Auswahl mobil erreichbar

- **changed**: Lektion 05-10 (Onlinemonitoring), Punkt „Beschränkte Paarung": Text aus aktualisiertem Material übernommen (`materials/01_Vorlesung/LaTeX/EvoAlg_5_SpezielleOptimierungsprobleme.tex`, Commit „Fehler in EvoAlg_5 in einer Notiz behoben") — heißt jetzt „Kinder sollen bspw. stärker in der Gegend ihrer Eltern bleiben, um bestimmte Konvergenz zu fördern" (zuvor: „…um Konvergenz zu vermeiden"). In allen drei Sprachversionen aktualisiert (de an der Quelle; en/fr entsprechend angepasst). Die offene Frage aus dem Vortag ist damit erledigt.
- **changed**: `content/.source-manifest.json` — Hash und Verbrauchsdatum der geänderten tex-Datei aktualisiert.
- **fixed**: Theme-Auswahl (Auto/Dunkel/Hell) ist jetzt auch auf Mobilgeräten auf jeder Seite direkt erreichbar: Auf Lektions-/Kursseiten erscheint sie fix oben rechts, weil die Sidebar dort ein Drawer ist; die Kopie in der Sidebar wird mobil verborgen, damit nie zwei Schalter sichtbar sind. Desktop: weiterhin Sidebar; Präambel: weiterhin fix oben rechts. `initTheme` steuert alle Instanzen.
- **orphaned-source**: keine.

## 2026-12-13 — Feedback-Runde 3: Semester-Schreibweise, Footer, lokalisierte MT-Hinweise, Dark Mode, Französisch

Umsetzung der Feedback-Punkte aus AGENTS.md §13 (Runde 3) sowie die französische Sprachversion.

- **fixed**: Semester-Schreibweise ohne „SS 2027" — Semester jetzt pro Sprache (`site-config.json` als Objekt): deutsch „SoSe 2027", englisch „Summer Semester 2027", französisch „Semestre d'été 2027"; gilt für Titel, Sidebar und Footer.
- **changed**: Footer-Zusatz „— Lernplattform, rein statisch, ohne Server" (und englische Entsprechung) entfernt — für Studierende irrelevant.
- **fixed**: Hinweis zur maschinellen Übersetzung ist jetzt lokalisiert — englische Fassung zeigt „Machine-translated" (englischer Text), französische „Traduction automatique"; die deutsche Default-Fassung zeigt den „Hinweis zur Erstellung". Keine deutschen Chrome-Texte mehr in der englischen Fassung (auch die `site.js`-Fallback-Texte sind englisch).
- **added**: **Dark Mode** mit expliziter Dreifach-Auswahl (Buttons Auto/Dunkel/Hell, aktive Wahl via `aria-pressed` markiert; **Standard: Auto**): Auto folgt der System-Einstellung (`prefers-color-scheme`), die Wahl wird in `localStorage` (`evo-alg.theme`) persistiert. Ein Inline-`<head>`-Skript wendet die gespeicherte Wahl vor dem Rendering an (kein Aufblitzen) und blendet die Auswahl nur bei vorhandenem JS ein (ohne JS: allein System-Präferenz, Auswahl verborgen). Dunkles Farbschema passt den grünen Akzent an (hellerer Akzent, dunkle Schrift auf Akzentflächen). Auswahl in der Sidebar (Lektions-/Kursseiten), auf der Präambel oben rechts fixiert; sämtliche hardcodierten Farben wurden durch CSS-Variablen ersetzt.
- **fixed**: Theme-Auswahl funktionierte auf der Präambel nicht (Schalter sichtbar, aber ohne Funktion) — die Präambel band kein `site.js` ein. Jetzt bindet `site/index.html` `site.js` + `#ui-strings` ein; `cleanup_stale` behält `site/assets/js/` für die Präambel bei.
- **translated**: **Vollständige französische Sprachversion** (`content/fr/`) — alle 6 Kapitel, 63 Lektionen und 6 Kapitel-Quizze (30 Fragen), Struktur identisch zum Deutschen. **Maschinell übersetzt** (`machine_translated: true` in jedem Kapitel-/Quiz-JSON) — **Review dringend empfohlen**. Pseudocode adaptiert (SOLANGE→TANT QUE, ENDE SOLANGE→FIN TANT QUE, WENN→SI, SONST→SINON, FÜR→POUR); lauffähige Code-Blöcke verwenden dieselben englischen Bezeichner wie die englische Fassung (Kommentare/Ausgaben französisch).
- **changed**: Eingebettetes Manifest pro Seite auf die für `site.js` nötigen Daten reduziert (Lektions-Slug + Anzahl) — keine Sprachdaten anderer Sprachen mehr im Seitenquelltext; `data/manifest.json` pro Sprache führt weiterhin das vollständige, lokalisierte Manifest.
- **orphaned-source**: keine.
- **open questions**:
  - Französisch wurde als Maschinenübersetzung ohne menschliche Verifikation erzeugt; fachliche und sprachliche Korrektur durch den Dozenten erbeten.
  - Lektion 05-10 (deutsches Original): Die Aussage „Kinder sollen stärker in der Gegend ihrer Eltern bleiben, um Konvergenz zu vermeiden" wirkt technisch fraglich (restriktive Paarung fördert typischerweise juist die Konvergenz) — wurde treu übersetzt; bitte inhaltlich prüfen.
  - Die übrigen 11 Ziel-Sprachen (es, it, pt, nl, ru, zh, ja, ko, pl, cs, tr) folgen in späteren Läufen.

## 2026-12-13 — Mehrsprachigkeit, Präambel, Navigations-UX (Feedback-Runde 2)

Umsetzung von vier Feedback-Punkten: leichtgewichtige Präambel als Startseite, einklappbares Seitenmenü mit Fortschrittsanzeige, Sprachumschalter und erste Sprachversionen.

- **added**: Neutraler Präambel-Startseite (`site/index.html`) an Stelle der textlastigen Übersicht: kurze Intro-Sätze, Sprachwahl-Kacheln und ein „Hinweis zur Erstellung" — die Plattform wurde mit Hilfe eines **lokal laufenden, mit regenerativ erzeugtem Strom betriebenen** Sprachmodells (**LLM Qwen4-35B-A3B**) erstellt, kann Fehler enthalten; Lernende sollen Informationen kritisch hinterfragen und mit dem Dozenten besprechen. Hinweis, dass auch die übrigen Sprachversionen maschinell erzeugt wurden, plus Feedback-Kontakt (mailto:christian.lins@haw-hamburg.de bzw. GitHub-Issue).
- **added**: Mehrsprach-Build. Jede Sprache wird unter `site/<lang>/` selbständig gebaut (eigene `index.html`, `pages/`, `assets/`, `data/`); `site/index.html` ist die neutrale Präambel. **Achtung (Strukturänderung):** Die deutsche Fassung liegt jetzt unter `site/de/` statt zuvor unter `site/`-Wurzel — alte Lektions-URLs ändern sich entsprechend.
- **added**: Einklappbares Seitenmenü — Kapitel als `<details>`/`<summary>` (ohne JS bedienbar), das Kapitel der aktuellen Seite ist aufgeklappt, der Rest zugeklappt. Mobil bleibt das Menü ein Drawer.
- **added**: Lernfortschritts-Anzeige in der rechten Whitespace (Desktop, `min-width: 64rem`): Fortschrittsbalken + „X von N Lektionen besucht", sticky. Nutzt denselben localStorage-Progress (`evo-alg.progress.visited`) wie bisher; auf Mobile/blenden aus und der bisherige Sidebar-Indikator greift.
- **added**: Sprachumschalter auf jeder Lektions- und Kursseite — verlinkt die aktuelle Seite in den jeweils anderen **gebauten** Sprachen (derzeit DE/EN), mit Link „Alle Sprachen" zurück zur Präambel. Noch nicht gebaute Sprachen werden nicht angezeigt (keine 404-Links); sie erscheinen automatisch, sobald übersetzt.
- **changed**: `site-config.json` — Sprachliste ersetzt durch die vom Dozenten genannte Zielmenge: `de, en, fr, es, it, pt, nl, ru, zh, ja, ko, pl, cs, tr` (ar/uk entfernt, 11 Sprachen ergänzt; ru beibehalten).
- **changed**: `scripts/build.py` auf Mehrsprachigkeit umgebaut (`build_language()` pro Sprache, Präambel-Erzeugung, Aufräumen veralteter Root-Strukturen und nicht mehr gebauter Sprachverzeichnisse). Markdown-Converter unverändert.
- **changed**: UI-Begriffe lokalisiert (de/en) für Quiz („Prüfen"/„Check", „Lösung & Erklärung"), Fortschritt, Code-Runner und Seitenchrome; Laufzeit-Texte werden als `#ui-strings` an `site.js` übergeben.
- **translated**: **Vollständige englische Sprachversion** (`content/en/`) — alle 6 Kapitel, 63 Lektionen und 6 Kapitel-Quizze. **Maschinell übersetzt** (per `machine_translated: true` in jeder `chapter.json` und jedem Quiz-JSON gekennzeichnet) — **Review dringend empfohlen**. Pseudocode-Schlüsselwörter adaptiert (SOLANGE→WHILE, ENDE SOLANGE→END WHILE, WENN→IF, FÜR→FOR, SONST→ELSE); Code-Beispiele inkl. Bezeichner und Ausgabe-Strings durchgängig englisch.
- **fixed**: Runnable-Code-Blöcke in der englischen Fassung vollständig englich gemacht (deutsche Bezeichner wie `pruefe`/`kinder`/`links` sowie deutsche `console.log`-Ausgabetexte übersetzt), Logik unverändert.
- **orphaned-source**: keine.
- **open questions**:
  - Die übrigen 12 Ziel-Sprachen (fr, es, it, pt, nl, ru, zh, ja, ko, pl, cs, tr) sind laut Absprache **noch nicht** übersetzt — folgt in einem separaten Lauf. Der Sprachumschalter zeigt aktuell nur DE/EN.
  - Englisch wurde als Maschinenübersetzung ohne menschliche Verifikation erzeugt; fachliche und sprachliche Korrektur durch den Dozenten erbeten.

## 2026-12-12 — Umstrukturierung nach Dozenten-Feedback (PR #2)

Umsetzung des Feedbacks aus AGENTS.md §13 (Farbdesign beibehalten; Struktur, Pseudocode-Begriffe, Praktikum, fehlende Vorlesungsteile).

- **changed**: Kapitel 1–4 von groben auf feingranulare Seiten umgestellt (Kap. 1: 4 → 14, Kap. 2: 2 → 10, Kap. 3: 1 → 5, Kap. 4: 2 → 8 Lektionen); pro Seite eine bis wenige Kernaussagen bzw. Übungen; Fluss pro Kapitel: Wissensseiten → Anwendungsseite mit lauffähigem Code → Quizseite am Kapitelende.
- **changed**: Kapitel „Praktikum\" (ehem. Kap. 5) **auf ausdrückliche Anweisung entfernt** — das Praktikum ist separat von den Vorlesungsinhalten. Die LaTeX-Quellen bleiben unverändert im `materials/`-Submodul; die zugehörigen Quizfragen wurden ersatzlos entfernt.
- **fixed**: Pseudocode-Schlüsselwort `WÄHRE` überall durch `SOLANGE` ersetzt (Dozenten-Feedback §13).
- **added**: Kapitel 5 „Spezielle Optimierungsprobleme" — 13 Lektionen (Randbedingungen, restriktive/tolerante Methoden, Dekoder- und Strafansätze, Mehrzieloptimierung mit Pareto-Dominanz, Hypervolume, zeitabhängige Probleme, approximative Bewertung, Koevolution) aus `materials/01_Vorlesung/LaTeX/EvoAlg_5_SpezielleOptimierungsprobleme.tex`.
- **added**: Kapitel 6 „Anwendung" — 13 Lektionen (Fehlersuche, Umgang mit Zufall/Seeds, Parameteränderungen, Population und Diversität, problem-spezifisches Wissen, Ergebnis-Sicherung, Statistik und Dokumentation, Theorie/Praxis in der EA-Forschung, No-Free-Lunch-Theorem, Monte-Carlo-Simulation, Fallstudien OWAS-Haltungsklassifikation und PID-Regler-Online-Optimierung) aus `materials/01_Vorlesung/VL_EvoAlg_6_Anwendung.pptx`.
- **changed**: `scripts/build.py` — (a) Intro-Text ohne Praktikum-Bezug; (b) Build räumt veraltete Lektionsseiten, Quizdaten und ungenutzte Medien in `site/` automatisch auf (`ackley.png` wird seitdem nicht mehr kopiert, da das Praktikum entfallen ist); (c) `site-config.json`: `chapter_order` auf 6 Kapitel erweitert.
- **generated**: 30 Quizfragen (6 Kapitelabschluss-Quizze: 6+6+3+5+5+5) — alle **review-empfohlen**. Kapitel 5/6 zusätzlich aus den Beamer- bzw. PPTX-Quellen abgeleitet.
- **fixed**: Interne Lektions-Links an die neue Seitenstruktur angepasst (z. B. GA-Übersicht, endliche Automaten, Perzeptron).
- **orphaned-source**: `materials/02_Praktikum/LaTeX/Lab01,02,03,05,06.tex` werden bewusst nicht mehr consumed (siehe „changed" oben); keine weitere verwaiste Quelle.
- **open questions**:
  - VL6-Folien 30–33 (Klassifikationsansatz, NEAT-Training, Ergebnis-Auszug) und Folie 35 (PID-Fallstudie) enthalten überwiegend **Abbildungen ohne Text** — sie wurden nicht in die Lektionen übernommen. `python-pptx` und `libreoffice` sind in der Umgebung nicht verfügbar; die Extraktion erfolgte über Python-Stlib (zipfile + ElementTree). Falls die Abbildungen umgesetzt werden sollen, wird ein geeignetes Tool oder die Figures als PNG/Bildernames-copy benötigt.
  - Die Fallstudien verweisen auf Bachelorarbeiten (T. Bossert, Uni Oldenburg; G. Graf) — Verlinkung nur als Klarnamen, ohne URL (keine externen Links ohne Freigabe).

## 2026-12-12 — Initiale Version (Deutsch)

- **added**: Repository-Gerüst gemäß AGENTS.md: `site-config.json`, `scripts/build.py` (statischer Build, nur Python-Stdlib), `scripts/site/style.css`, `scripts/site/site.js`, `content/.source-manifest.json` (entdecktes `materials/`-Layout + SHA-256 der verbrauchten Quellen).
- **added**: Kapitel 1 „Einführung in evolutionäre Algorithmen" — 4 Lektionen (Entstehung der Arten; Biologie → EA; Bergsteigeralgorithmus; Grundprinzipien), umgesetzt aus `materials/04_Skript/EvolAlgo/01_einfuehrung.tex` (+ Vorbemerkungen aus `00_vorwort.tex`).
- **added**: Kapitel 2 „Genetische Algorithmen" — 2 Lektionen (GA; Differential Evolution) aus `02_genetischeAlgorithmen.tex`.
- **added**: Kapitel 3 „Evolutionäre Programmierung" — 1 Lektion (Endliche Automaten) aus `03_evolutionaereProgrammierung.tex`.
- **added**: Kapitel 4 „Neuroevolutionäre Algorithmen" — 2 Lektionen (KNN-Grundlagen; NEAT) aus `06_neuro.tex`.
- **added**: Kapitel 5 „Praktikum" — 5 Lektionen aus `materials/02_Praktikum/LaTeX/Lab01,02,03,05,06.tex` (deutsche Fassungen).
- **added**: Medien `site/assets/media/ackley.png` und `fletcher_powell.png` (Kopien aus `materials/06_Plots/`, nur referenzierte Dateien; Mapping in `content/.source-manifest.json` bzw. `MEDIA_MAP` in `scripts/build.py`).
- **added**: Statische Lernplattform `site/` (Index, 14 Lektionsseiten, Sidebar-Navigation, Breadcrumbs, Vor/Zurück-Pager, Fortschrittsanzeige, Quiz-Interaktion und JS-Code-Runner als Progressive Enhancement; alle Inhalte ohne JavaScript lesbar).
- **generated**: 42 Quizfragen (14 Lektionen × 3) — alle **review-empfohlen**. Ausgangsbasis: Concepts aus Skript-Quellen und Aufgabenblättern; Formulierung und Distraktoren teils generiert.
- **generated**: Interaktives Hill-Climbing-Beispiel (JavaScript) in Lektion 1.3.
- **fixed**: keine (erster Lauf).
- **translated**: keine — initiale Fassung nur in `de`; `en`, `ar`, `uk`, `ru` sind in `site-config.json` vorbereitet, aber leer (Fallback greift).
- **orphaned-source**: keine.
- **open questions**:
  - `Lab04.tex` ist leer (0 Bytes) — Aufgabenblatt 4 fehlt im Material und wurde nicht umgesetzt.
  - Skript-Kapitel 4 (Evolutionäre Strategien), 5 (GP), 7–10 sind im Material reine Platzhalter (`\TODO`); Kapitel 1 („Was ist Optimierung?"), 2 (binärer GA, mathematische Modellierung, Varianten, Exkurs funktional), 3 (FSM-Anwendungen), 6 (GA-Training, NEAT-Training, Indirect Encodings) respectively ebenfalls. Diese Abschnitte wurden als „Arbeitsstand des Skripts"-Hinweise kenntlich gemacht, aber nicht erfunden.
  - `01_einfuehrung.tex` referenziert Bilder (`Charles_Darwin_seated_crop.jpg`, `Gregor_Mendel.jpg`) und `06_neuro.tex` PDF-Grafiken (`perceptron.pdf`, `ReLU.pdf`, `MultilayerPerceptron.pdf`, `NEAT-Encoding.pdf`), die im `materials/`-Submodul **nicht** enthalten sind — diese Lektionen wurden ohne Abbildungen umgesetzt.
  - Die Ackley-Formel in `Lab01.tex` enthält (vermutlich versehentlich) keine Wurzel über `Σ x_i²/n`; auf der Seite wurden die gängige Form **mit** Wurzel und die Standard-Parameter verwendet — bitte prüfen.
  - `Lab02.tex` verweist auf `sensordata.csv` (beiliegende Datei des Aufgabenblatts), die nicht im Material enthalten ist.
  - `01_Vorlesung/` (PPTX-Folien, LaTeX-Beamer) und `00_Literatur/` (PDFs) wurden noch nicht in Lektionen umgesetzt: PPTX-Extraction steht im aktuellen Workflow aus, PDF-Extraktion ist ohne geeignete Tools nicht zuverlässig möglich.
  - Der Aushang nennt als Semester „Sommersemester 2027" — in `site-config.json` als „SS 2027" eingetragen; bitte bestätigen.