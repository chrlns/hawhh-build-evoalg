In dieser Lektion tragen wir die wesentlichen Grundprinzipien evolutionärer Algorithmen zusammen und zeigen, welche biologischen Prinzipien dabei Vorbild waren.

## Iterative Anpassung

Wie am [Bergsteigeralgorithmus](01-03-bergsteigeralgorithmus.html) zu sehen war, läuft die Suche nach dem Ziel in kleinen, unabhängigen Schritten. Nach jedem Schritt wird ggf. geprüft, ob wir uns noch auf dem richtigen Weg befinden, und eventuell die Richtung angepasst. Dieses schrittweise Vorgehen nennen wir **iterativ**.

Dieses Prinzip finden wir auch in der Biologie: Es entsteht nicht plötzlich das perfekte Lebewesen, sondern mit kleinen Anpassungen in jeder neuen Generation (also dem Iterationsschritt) gelingt eine Anpassung an die sich ändernde Umwelt.

:::note{title="Aktuelles Beispiel"}
Da wir Menschen den Planeten durch unsere industriellen Einflüsse so stark verändern, kann es in einigen Ökosystemen passieren, dass es den Lebewesen nicht mehr gelingt, durch kleinere Anpassungen an die disruptiven Änderungen anzupassen. Die Folge: Einzelne Arten und damit ganze Ökosysteme sterben aus.
:::

## Population

Wie in der Natur Populationen von Lebewesen wetteifern, setzen auch EA mehrere Lösungskandidaten gleichzeitig ein. Wir verwenden in aller Regel eine Menge von Lösungskandidaten (genannt **Population**), die über die Iterationen des Algorithmus hin optimieren.

## Variation und Selektion

Die Natur erzeugt (unfreiwillig) beim Kopieren des genetischen Codes gelegentlich Fehler: Die DNA wird nicht perfekt kopiert, die Kopie enthält bisweilen kleinere Fehler — sogenannte **Mutationen**. Mutationen können sich auf das Lebewesen auswirken, sowohl positiv als auch negativ:

- Negative Mutationen entwickeln sich unvorteilhaft im Vergleich zu nicht mutierten Varianten (z. B. bei der Reproduktionsfähigkeit oder Tarneigenschaft).
- Positive Mutationen schaffen einen Überlebensvorteil und setzen sich durch. Bakterien gelingt es so z. B. relativ rasch, sich an Antibiotika anzupassen: Nur Bakterien mit vorteilhafter Mutation überleben die Behandlung und sind resistent.

In der Natur findet mittels Überleben eine **implizite Selektion** statt; diese Auswahl bildet den Ausgang für die nächste Generation.

EA nutzen die Mutation als wichtigen Schritt, um **Variation** in die Population einzubringen: Kleinere zufällige Änderungen an einzelnen Dimensionen einer möglichen Lösung bringen die Heuristik mit in die EA. Die Selektion geschieht bei EA dagegen **explizit**: Mittels Evaluation der Individuen durch die Zielfunktion kann der EA entscheiden, welche Lösungskandidaten aussortiert und welche in die nächste Generation übernommen werden. Das Überleben der besten Kandidaten ist jedoch kein Muss — EA können auch nur mit Rekombination und Vererbung zum Ziel kommen.

## Rekombination und Vererbung

In der Natur gelingt es erfolgreichen Lebewesen, sich zu paaren (bei geschlechtlicher Vermehrung) oder solange zu überleben, bis sie Nachkommen produzieren konnten (z. B. Bakterien). Dabei wird der genetische Code der Eltern beibehalten bzw. **kombiniert**, um ein angepasstes Genom für die Nachkommenschaft zu erzeugen.

Dieses Prinzip nutzen auch EA. Die Idee: Individuen, die schon recht nahe an der gesuchten Lösung sind (basierend auf dem Ergebnis der Fitnessfunktion), kann man **kombinieren**, um noch näher an das Optimum zu kommen.

:::quiz{src="01-04-grundprinzipien.quiz.json"}
:::