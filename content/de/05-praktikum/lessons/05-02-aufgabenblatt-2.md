**Lernziele**

- Eine Implementierung des Differential-Evolution-Algorithmus (DE) kennenlernen und verwenden.
- Eine komplexere Fitnessfunktion nutzen, die Messwerte einbezieht.
- Die Optimierungsergebnisse von GA und DE vergleichen und darstellen.

## Aufgabe 1: Differential Evolution (DE)

### Welche Implementierung?

Sie haben mehrere Möglichkeiten:

- Nutzen Sie die aus der Vorlesung bekannte Python-Implementierung von DE aus dem Paket `scipy.optimize`, **oder**
- Erstellen Sie eine eigene Implementierung mit Hilfe von Jenetics. Jenetics unterstützt DE nicht direkt, es sollte aber möglich sein, mit eigenen genetischen Operatoren DE zu implementieren, **oder**
- Erstellen Sie eine komplett eigene Implementierung.

Dokumentieren Sie, welche DE-Variante die von Ihnen genutzte Implementierung verwendet. Testen Sie den DE mit den bekannten Benchmark-Funktionen auf Korrektheit. Nutzen Sie die **Ackley-Funktion**, um den DE mit dem GA zu vergleichen.

## Aufgabe 2: Messwerte in der Fitnessfunktion

Die bisher bekannten Benchmark-Funktionen sind einfach zu implementieren und schnell in der Auswertung, allerdings nicht sonderlich praxistauglich. Wir gehen nun ein realistischeres Optimierungsproblem an.

 Nehmen wir an, Sie haben Messwerte von einem Bewegungssensor erhalten (z. B. von einer **Inertial Measurement Unit (IMU)**, wie sie typischerweise in Smartphones integriert ist). Die Messwerte erhalten Sie in einer CSV-Datei; in jeder Zeile steht ein Messwert (beiliegende Datei `sensordata.csv` zum Aufgabenblatt).

Interessant ist die Spalte `Acc.Abs`, welche die **Absolutbeschleunigung** des Sensors angibt (inklusive Erdbeschleunigung — die sollte man subtrahieren: −9.81). Achten Sie beim Einlesen auf die Bedeutung von Komma und Punkt: Das führt manchmal zu Fehlern (unsinnige Zahlenwerte), wenn z. B. Java den Punkt nicht als Dezimaltrenner interpretiert.

## Aufgabe 3: Funktionsanpassung (Fitting)

Die Messwerte folgen einer **periodischen Schwankung**. Wir passen die Messwerte an eine Modellfunktion an (*fitting*), welche sie ungefähr beschreibt. Wegen der Periodizität bietet sich eine Sinusfunktion an, an der wir Frequenz und Amplitude ablesen können:

```text
y(t) = A · sin(ω·t + ρ) + D
```

Da die Messwerte aber keine Positionsänderungen, sondern **Beschleunigungswerte** darstellen, ist die **zweimal abgeleitete** Sinusfunktion als Modellfunktion passender:

```text
f(t) = −A·ω² · sin(ω·t + ρ)
```

Gesucht sind die drei Parameter `A`, `ω` und `ρ`, bei denen der Abstand der Funktion zu den Messwerten minimal wird (**Summe der kleinsten Quadrate**).

Probieren Sie verschiedene **Hyperparameter** (DE-Variante, Populationsgröße, `F`, `CR`) für den DE aus und plotten Sie die gefundenen Sinusfunktionen zusammen mit den Messwerten (z. B. die ersten 1000 Messwerte).

:::quiz{src="05-02-aufgabenblatt-2.quiz.json"}
:::