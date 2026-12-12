# Changelog

Agent-geführtes Änderungsprotokoll der Lernplattform. Alle Einträge sind mit
`added`, `generated`, `changed`, `translated`, `fixed` oder `orphaned-source` getaggt.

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