```text
Population := {NP zufällige Individuen, nur Knoten für Ein- und Ausgabe}
SOLANGE Abbruchkriterium nicht erfüllt
    Bestimme die Fitness eines jeden Individuums in der Population
    Entferne Individuen mit Fitness = 0
    Teile Population in Spezies
    Wähle beste Individuen als Elite
    Erzeuge Nachkommen
    Mutation: füge zufällig Neuron-Gene oder Connection-Gene hinzu
ENDE SOLANGE
```

Im Einzelnen:

- Aus jedem Individuum (Genotyp) wird ein auswertbares KNN erzeugt und gegen den Testdatensatz evaluiert. Ist die Fitness minimal (Fitness = 0), wird das Individuum entfernt.
- Die Population wird anhand eines Abstandsmaßes und eines Schwellwerts in verschiedene Spezies eingeteilt. Zu Beginn gehört die gesamte Population zu einer Spezies und diversifiziert sich im Laufe des Algorithmus.
- Die besten Individuen einer Spezies werden als Elite für die nächste Generation geschützt.
- Innerhalb jeder Spezies werden Nachkommen erzeugt — das Spezies-Konzept stellt sicher, dass nur **kompatible Individuen rekombiniert** werden.
- Am Ende werden zufällig Neuron- oder Connection-Gene in die Genome eingefügt. Die temporär erzeugten KNN werden verworfen; nur der Genotyp bleibt über einen Generationenlauf bestehen.

:::note{title="Arbeitsstand des Skripts"}
Die Abschnitte „Indirect Encodings" (z. B. Cellular Encoding, HyperNEAT, L-System-basierte Embryogeny) sind im Vorlagenskript derzeit noch Platzhalter.
:::
