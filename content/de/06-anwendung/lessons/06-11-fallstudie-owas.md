## Die Anwendung

Ziel: **Schädliche Körperhaltungen erkennen** — sensorisch erfasst mit einem **inertialen Motion-Capture-Anzug**.

Warum ist Automatik nötig? Manuelle Beobachtung ist unzuverlässig:

- **OWAS** (Ovako Working Posture Analysing System) bewertet eine Körperhaltung in **drei Kategorien: Arme, Rücken, Beine**.
- Bewertungsintervall: alle **30–60 Sekunden**.
- Die Inter-Beobachter-Zuverlässigkeit wurde im Rahmen einer Vorstudie bestimmt [Lins 2020]. Vergleichswerte aus [Diego-Maz and Alcaide-Marzal 2014] zeigen große Schwankungen — zum Beispiel bei den Beinen nur 66 % bis 98 % Übereinstimmung zwischen Beobachtern.

## Ansatz: Klassifikationsmodell mit NEAT

Statt der manuellen OWAS-Bewertung trainiert ein **neuroevolutionäres Klassifikationsmodell**: Ein mit **NEAT** trainiertes Netzwerk ordnet die Anzugdaten Körperhaltungen zu (vergleiche [NEAT-Algorithmus](04-07-neat-algorithmus.html)).

## Diskussion

Die Klassifikationsergebnisse sind ausbaufähig. Mögliche Gründe:

- Widersprüche in den Daten,
- zu wenige Daten,
- Anzugfehler und Kalibrierungsfehler,
- Faltenwurf der Kleidung.

Ansätze zur Verbesserung:

- mehr Daten …
- Constraints im Skelett modellieren,
- binäre Klassifikatoren.

* Bachelorarbeit Tobias Bossert, Uni Oldenburg.
