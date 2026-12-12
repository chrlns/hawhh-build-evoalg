Es gibt insgesamt **sechs Aufgabenblätter** für das Praktikum im Modul *Evolutionäre Algorithmen*, die teilweise aufeinander aufbauen. Es ist daher (eigentlich immer) sinnvoll, Ihre Programme sorgfältig und gut strukturiert zu erstellen, sodass Sie sie in den nachfolgenden Aufgabenblättern wiederverwenden können.

:::note{title="Hinweis"}
Aufgabenblatt 4 ist im Material derzeit leer (Platzhalter) und daher auf dieser Seite nicht enthalten.
:::

## Aufgabenblatt 1 — Hill Climbing und Jenetics

**Lernziele**

- Eine Variante des Hill-Climbing-Algorithmus implementieren.
- Ein Problem mit dem Hill-Climbing-Algorithmus lösen und die Ergebnisse analysieren.
- Das Framework Jenetics für das Implementieren evolutionärer Algorithmen einrichten und kennenlernen.
- Den genetischen Algorithmus (GA) mit Jenetics verwenden und die Ergebnisse analysieren.

**Literaturhinweis:** Kapitel 2.6 „Hill Climbing" aus Simon, *Evolutionary Optimization Algorithms*.

### Aufgabe 1: Algorithmus implementieren

Implementieren Sie den Hill-Climbing-Algorithmus in einer Programmiersprache Ihrer Wahl (vorzugsweise Java — dann können Sie die zweite Aufgabe gleich ergänzen), wie Sie ihn in der Vorlesung kennengelernt haben. Alternativ können Sie auch eine Variante aus Simons Buch implementieren.

### Aufgabe 1b: 2D-Sphere-Funktion

Als ersten Test implementieren Sie die 2D-Sphere-Funktion und finden Sie ihr Minimum mit dem Hill-Climbing-Algorithmus:

```text
f(x) = Σ (i=1..d) x_i²,   x_i ∈ [−5.12, 5.12]
```

Die Funktion ist vergleichsweise einfach, da sie nur **ein globales Minimum** am Punkt (0, …, 0) hat.

### Aufgabe 1c: Ackley-Testfunktion

Erweitern Sie Ihren Code, sodass statt der Sphere-Funktion die zweidimensionale Ackley-Funktion verwendet wird:

```text
f(x) = 20 + e − 20 · exp(−0.2 · √(Σ x_i²/n)) − exp(Σ cos(2π·x_i)/n)
```

![Zweidimensionale Ackley-Funktion](../assets/media/ackley.png)

Die Ackley-Funktion ist deutlich komplexer. **Was beobachten Sie? Wird das globale Minimum bei (0/0) erreicht?**

### Aufgabe 2: Ausprobieren von Jenetics

Im weiteren Verlauf von Vorlesung und Praktikum arbeiten wir mit dem Java-Framework **Jenetics** (jenetics.io), das sich für die rasche Implementierung evolutionärer Algorithmen in modernem Java sehr gut eignet.

- Nutzen Sie Jenetics, um den genetischen Algorithmus (GA) mit den beiden Testfunktionen auszuprobieren. Was beobachten Sie?
- Experimentieren Sie mit unterschiedlichen **Populationsgrößen** und **Mutationsraten**.

### Aufgabe 3: Daten sammeln

Erweitern Sie Ihr Programm, sodass es für jede Generation Informationen zeilenweise in eine **CSV-Datei** speichert. Nützlich sind z. B. Generationennummer, Fitness des besten/schlechtesten Individuums, durchschnittliche Fitness. Visualisieren Sie die Daten gerne mit einer geeigneten Software (z. B. Java-Bibliothek HanSolo/charts, Python matplotlib, R oder ein Tabellenkalkulationsprogramm).

:::quiz{src="05-01-aufgabenblatt-1.quiz.json"}
:::