## Das No-Free-Lunch-Theorem

> „All optimization algorithms perform equally well when averaged over all possible problems."
> — Wolpert und Macready, 1997

Warum macht man sich dann noch Gedanken über Optimierungsalgorithmen?

- Für **bestimmte Probleme** kann Algorithmus A besser sein als Algorithmus B.
- Allgemeine Aussagen wie „Algorithmus C ist der beste EA" sind schwierig.
- Ist DE zum Beispiel besser als zufälliges Raten (Random Search)? Das NFL-Theorem sagt: im Mittel **nein**! DE **kann** allerdings für bestimmte Probleme besser sein — vielleicht auch für die, die uns typischerweise interessieren.
- Es gibt also keinen Algorithmus, der für **alle** Optimierungsprobleme besser ist als jeder andere. Es gibt aber einen Algorithmus, der für eine **definierte Teilmenge** von Problemen besser ist.
- Unsere Aufgabe: **EAs zu finden, die auf einer definierten Menge von Optimierungsproblemen gut funktionieren.**

## Aussagen korrekt begrenzen

Wer Algorithmen nur auf einer Teilmenge von Problemen testet, darf Aussagen **nur über diese Teilmenge** treffen:

- So **nicht**: „Wir sehen also, dass A für die Funktionsoptimierung besser ist als B."
- Eher **so**: „Wir sehen also, dass A für die Optimierung der in dieser Arbeit untersuchten Funktionen besser ist als B."
