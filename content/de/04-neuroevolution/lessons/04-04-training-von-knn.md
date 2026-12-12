Für das Training von MLP wird in den meisten Fällen ein **Gradientenabstiegsverfahren** genutzt, etwa der Backpropagation-Algorithmus.

Wie im nächsten Kapitel gezeigt wird, können aber auch **evolutionäre Algorithmen** zum Trainieren von KNN genutzt werden — sowohl für die Gewichte als auch (beim NEAT-Algorithmus) für die Topologie des Netzes. Evolutionäre Verfahren benötigen dafür keine Differenzierbarkeit und arbeiten direkt auf der Bewertung des Netzes (z. B. erreichte Punktzahl in einer Simulation).

:::note{title="Arbeitsstand des Skripts"}
Die Abschnitte „Training der Gewichte mit GA" (inkl. Enforced Sub-Populations) und „Andere direkte Kodierungen" (inkl. CMA-ES) sind im Vorlagenskript derzeit noch Platzhalter.
:::
