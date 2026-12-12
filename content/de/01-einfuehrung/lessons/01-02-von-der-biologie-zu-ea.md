Die Evolutionsbiologie inspirierte in den 1950er- und 1960er-Jahren Forschende zur Entwicklung genetischer Algorithmen, welche die Grundprinzipien der Biologie bei der Kodierung der charakteristischen Merkmale von Lebewesen in genetischen Codes übernahmen. Die Intention war zunächst, künstliches Leben innerhalb eines Computersystems zu schaffen bzw. die numerische Simulation der Evolution durchzuführen.

## Eigenschaften von Algorithmen

Erinnern wir uns daran, welche Eigenschaften ein Algorithmus besitzt:

1. **Endlichkeit**: Ein Algorithmus terminiert, d. h. er endet nach einer endlichen Anzahl von Schritten.
2. **Definiertheit**: Ein Algorithmus besteht aus einer endlichen Anzahl wohldefinierter Schritte; es ist also klar, was getan werden soll.
3. **Ein- und Ausgaben**: Ein Algorithmus arbeitet mit null oder mehr Eingabewerten und hat einen oder mehr Ausgabewerte.
4. **Effektivität**: Ein Algorithmus besteht aus einfachen und prinzipiell in endlicher Zeit ausführbaren Einzelschritten.

Wer bestimmt die Anweisungen des Algorithmus? Das tun wir Menschen, z. B. wenn wir einen Sortieralgorithmus verwenden. Die Ausgaben klassischer Algorithmen sind **deterministisch**: Bei genauer Kenntnis des Algorithmus und der Eingabewerte können wir die Ausgabe vorhersagen bzw. reproduzierbar bestimmen.

## Evolutionäre Algorithmen als Heuristiken

Bei evolutionären Algorithmen gelingt uns das in der Regel nicht, denn hier kommt der **Zufall** ins Spiel. EA gehören daher zur Klasse der *heuristischen Algorithmen*. Sie bilden dort eine Untergruppe, weil EA spezielle heuristische Algorithmen sind, die Prozessen der Natur nachempfunden sind — bisweilen spricht man auch von naturinspirierten Algorithmen.

Betrachtet man die Umgebung, die auf einen Organismus einwirkt, als Eingabe und den bestmöglich angepassten Organismus als Ausgabe, dann entspricht der Prozess der Evolution dem (evolutionären) Algorithmus.

Durch die zufällige Mutation und Selektion sind EA nicht mehr deterministisch in Bezug auf ihr Ergebnis: Ein bestimmtes Ergebnis ist (sofern man den Zufall nicht kontrolliert) nicht vorhersagbar. EA liefern ein nährungsweise vorhersagbares, aber nicht zwingend exaktes Ergebnis. Der Nachweis zur Konvergenz von EA wurde zumindest teilweise erbracht (GA mit Elitismus).

## Die vier gemeinsamen Eigenschaften

Von EA existieren dutzende Varianten, die jedoch üblicherweise gemeinsame Eigenschaften in unterschiedlichen Ausprägungen aufweisen:

- **Population aus unterschiedlichen Individuen** (Lösungskandidaten, Agenten): Es existiert eine Population mit *NP* Individuen, wobei jedes Individuum eine mögliche gesuchte Lösung darstellt. Die Lösung kann direkt (Phänotyp) oder indirekt (Genotyp) kodiert sein. Die Individuen werden i. d. R. zufällig innerhalb eines festgelegten Suchraums initialisiert (*Exploration*).
- **Selektion von Individuen**: Es findet eine Bewertung der Individuen statt, anhand derer diese ausgewählt werden, um Nachfolger zu produzieren oder direkt in die nächste Generation übernommen zu werden (*Exploitation*). Es kann auch die umgekehrte Selektion stattfinden, um Individuen zu entfernen, die keine Mindestbewertung erreicht haben (*Extinction*).
- **Vererbung von Charakteristiken der Eltern auf Kind-Individuen**: Die Charakteristiken werden als Genom — im Computer als Bitfolge, Vektor oder strukturierter Datentyp — abgebildet.
- **Zufällige Mutation des Genoms**: Beim Übergang von einer Generation auf die nächste gibt es zufällige Mutationen des Genoms einzelner (oder aller) Individuen. Damit werden immer neue Variationen der Lösungen produziert; die Mutationsrate wird typischerweise mit zunehmender Generation verringert.

## Die vier klassischen Varianten

Seit der Entwicklung (oder besser: Entdeckung) der ersten EA in den 1960er-Jahren haben sich vier grundlegende Varianten herauskristallisiert — die klassischen evolutionären Algorithmen:

| Variante | Englisch | Kapitel |
| --- | --- | --- |
| Genetische Algorithmen (GA) | genetic algorithms | [Kapitel 2](02-01-genetischer-algorithmus.html) |
| Evolutionäre Programmierung (EP) | evolutionary programming | [Kapitel 3](03-01-endliche-automaten.html) |
| Evolutionäre Strategien (ES) | evolutionary strategies | (folgt) |
| Genetische Programmierung (GP) | genetic programming | (folgt) |

Darauf aufbauend existieren weitere und komplexere Varianten, z. B. **Differential Evolution** (siehe [Abschnitt 2.2](02-02-differential-evolution.html)), **Ant Colony Optimization** und **Particle Swarm Optimization**. Zusätzlich gibt es EA zur Topologieerstellung und zum Training künstlicher neuronaler Netze — die *Neuroevolution* (siehe [Kapitel 4](04-01-grundlagen-knn.html)).

:::note{title="Begriffe"}
Der Begriff *Evolutionäre Algorithmen* wird hier als übergeordnete Kategorie verwendet. Ein manchmal verwendeter Synonym (vor allem im Englischen) ist *Evolutionary Computation* (EC). EC und EA sind ein wesentliches Teilgebiet der *Computational Intelligence* (CI) und der Künstlichen Intelligenz (KI).
:::

## EA als Optimierungsverfahren

Die ersten EA wurden entworfen, um biologische Anpassungsprozesse zu untersuchen oder Künstliche Intelligenz durch simulierte Evolution zu schaffen. Schnell wurde jedoch klar, dass sich EA auch für die Lösung von **Optimierungsproblemen** eignen. Typisch ist die Optimierung bzw. nährungsweise Bestimmung von Funktionen oder Funktionsparametern; man spricht dann auch von *optimierenden EA*.

:::quiz{src="01-02-von-der-biologie-zu-ea.quiz.json"}
:::