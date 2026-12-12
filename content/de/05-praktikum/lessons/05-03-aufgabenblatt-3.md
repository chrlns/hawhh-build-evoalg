**Lernziele**

- Eine Implementierung des NEAT-Algorithmus kennenlernen und anwenden können.
- Ein künstliches neuronales Netz (KNN) zur Steuerung eines Agenten trainieren.

**Literaturhinweise** (neben den Vorlesungsunterlagen):

- Kapitel 1 über neuroevolutionäre Algorithmen aus *Hands-On Neuroevolution with Python*.
- Kapitel 2 enthält ab S. 39 eine Einführung in die `neat-python`-Bibliothek.

## Aufgabe: Einen Agenten trainieren

Ihre Aufgabe in diesem Praktikum ist es, ein neuronales Netz mit Hilfe von **NEAT** zu trainieren, das einen **Agenten durch ein Labyrinth steuert**.

Das zugehörige Aufgabenblatt zeigt ein zufallsgeneriertes Labyrinth: Startpunkt des Agenten ist das blaue Quadrat, Zielpunkt das rote Quadrat. Ziel des Agenten ist es, den Startpunkt mit dem Zielpunkt zu verbinden — gesteuert ausschließlich durch das evolvierte Netz.

### neat-python installieren

Installieren Sie die Python-Bibliothek `neat-python` in Ihrer Umgebung.

### Code-Vorlage studieren

Studieren Sie die bereitgestellte Code-Vorlage und machen Sie sich mit dem Zusammenspiel aus Labyrinth-Umgebung, Netzwerk und NEAT-Konfiguration vertraut.

### Code vervollständigen

Vervollständigen Sie den Code so, dass das Training läuft: Das Netz lernt über die Generationen, welche Aktionen (Bewegungen) es in welcher Situation ausführen soll, um das Ziel zu erreichen.

### Experimentieren Sie!

Verändern Sie Parameter (z. B. Populationsgröße, Kompatibilitätsschwellwert für Spezies) und beobachten Sie, wie sich Trainingserfolg und Topologie des resultierenden Netzes verändern.

:::quiz{src="05-03-aufgabenblatt-3.quiz.json"}
:::