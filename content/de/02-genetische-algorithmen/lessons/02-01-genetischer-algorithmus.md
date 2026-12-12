Genetische Algorithmen (GA) waren die **ersten EA** und ursprünglich nicht zur Optimierung, sondern als Instrument zur Untersuchung adaptiver Systeme gedacht.

An der Entstehungsgeschichte des GA waren mehrere Personen beteiligt: **Nils Barricelli**, ein italienisch-norwegischer Mathematiker, war nicht an der Biologie oder Optimierung interessiert, sondern wollte künstliches Leben im Computer mit Hilfe von Prozessen erschaffen, die er in der Natur fand (z. B. Mutation oder Reproduktion). **Alexander Fraser** und **James Barker** waren als Biologen dagegen an der biologischen Evolution interessiert, die sie nicht direkt beobachten konnten und daher mit dem Computer simulieren wollten.

## Der Algorithmus

Der grundlegende genetische Algorithmus lässt sich als Pseudocode schreiben (nach Simon, *Evolutionary Optimization Algorithms*):

```text
Benötige: Mutationsrate p_m
Population := {NP zufällige Individuen x_i}
WÄHRE Abbruchkriterium nicht erfüllt
    Bestimme die Fitness f(x_i) jedes Individuums in der Population
    Kinder := {}
    WÄHRE |Kinder| < |Population|
        Wähle Paar (x_j, x_k) aus Population für Fortpflanzung
        Erzeuge Kinder v1, v2 aus x_j, x_k
        Kinder := Kinder ∪ {(v1, v2)}
    ENDE WÄHRE
    Mutiere zufällig Kinder mit Wahrscheinlichkeit p_m
    Population := Kinder
ENDE WÄHRE
```

Der gezeigte Algorithmus ist unspezifisch für viele verwendete Operationen — im Folgenden gehen wir auf die einzelnen Entscheidungen ein.

## Initialisierung und Suchraum

Die zufällige Initialisierung der Population bestimmt den **Suchraum** des Algorithmus und hat damit Einfluss insbesondere auf die Laufzeit:

- Ist der Suchraum **zu groß** gewählt, konvergiert der Algorithmus sehr langsam.
- Ist der Suchraum **zu klein** gewählt, wird sein Potenzial beim Finden von Lösungen eingeschränkt.

## Abbruchkriterium

Das Abbruchkriterium ist in der Regel entweder eine **maximale Anzahl von Generationen** oder eine **Fehlerschwelle**, die von der besten Lösung unterschritten werden muss.

## Fitness- und Kostenfunktion

Einen wesentlichen Einfluss auf die Performanz eines GA hat die Auswertung der Fitnessfunktion — sie ist der anwendungsspezifische Teil des Algorithmus. Die Funktion bewertet die Tauglichkeit eines Lösungskandidaten und liefert einen Fitnesswert zurück:

- Ist das Problem als **Minimierungsproblem** formuliert, spricht man von **Kostenfunktion**.
- Bei **Maximierung** spricht man von **Fitnessfunktion**.

Beides sind *Zielfunktionen* (engl. *objective function*):

```text
min_x f(x)  ⇒  f ist Kostenfunktion oder Zielfunktion
max_x f(x)  ⇒  f ist Fitnessfunktion oder Zielfunktion
```

## Selektion der Eltern

Wie ein Elternpaar für die Fortpflanzung ausgewählt wird, ist im Pseudocode noch nicht spezifiziert. In den meisten Varianten wird das Elternteil zufällig gewählt, wobei die **Auswahlwahrscheinlichkeit proportional zur Fitness** ist: Je näher das Individuum bereits an einer möglichen Lösung ist, desto wahrscheinlicher ist es, für die Reproduktion ausgewählt zu werden. Selbst die Anzahl der Eltern für die Fortpflanzung wird variiert.

## Rekombination (Crossover)

Auch die Erzeugung der Kind-Individuen ist unspezifisch; es existieren die unterschiedlichsten Varianten. In einer einfachen Variante werden die Vektoren der beiden Eltern **elemente-weise zufällig** für ein Kind ausgewählt.

## Mutation

Mit einer bestimmten Wahrscheinlichkeit (der **Mutationsrate** `p_m`) wird jedes Individuum zufällig mutiert. Wird ein Individuum für die Mutation ausgewählt, so wird meist **eine Stelle im Genom** zufällig mutiert. Die Mutation kann dabei in einem kleinen Wertebereich bleiben oder sich über den kompletten zulässigen Wertebereich des Vektorelements erstrecken.

## Elitismus

In der Grundform des Algorithmus wird die Menge der neuen Kinder zur Population der nächsten Generation — in dieser Form „überlebt" keine Lösung der Elterngeneration. In EA existiert das Konzept des **Elitismus** (engl. *elitism*): Der Teil der Elterngeneration mit der höchsten Fitness wird **ohne Änderung** in die neue Generation übernommen (entsprechend weniger Kinder werden erzeugt). Damit wird sichergestellt, dass bereits sehr gute Lösungen nicht verloren gehen.

:::note{title="Warum Elitismus notwendig ist"}
Elitismus ist zwingend notwendig, damit der GA sicher zu einer Lösung konvergiert — andernfalls verhält er sich eher wie ein „Random Walk".
:::

## Direkte und indirekte Kodierung

Die hier beschriebenen GAs verwenden eine **direkte Kodierung**: Das kodierte „Genom" ist auch die eigentliche Lösung. In der Natur werden Gene (Genotyp) von der RNA in Proteine (Phänotyp) umgesetzt. Auch in GAs ist dieses Prinzip bekannt — z. B. beim Evolvieren von KNN, wie später am Beispiel des [NEAT-Algorithmus](04-02-neat.html) gezeigt wird.

:::quiz{src="02-01-genetischer-algorithmus.quiz.json"}
:::