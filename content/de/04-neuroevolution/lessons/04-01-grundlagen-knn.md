Künstliche neuronale Netze (KNN) sind den biologischen neuronalen Netzen nachempfunden, wie man sie im Gehirn von Wirbeltieren findet. KNN — wie auch ihre biologischen Vorbilder — bestehen aus **Neuronen**, die über **Synapsen** miteinander verbunden sind.

## Das Perzeptron

Zu einer ersten einfachen Modellierung eines Neurons gehört das Ende der 1950er-Jahre von Frank Rosenblatt vorgestellte **Perzeptron**. Das Perzeptron besitzt *n* Eingänge; jede eingehende Verbindung ist mit einem reellen Gewicht `w_i` gewichtet.

Ein Perzeptron berechnet die mit `w` gewichtete Summe `z` seiner *n* Eingaben `x`:

```text
z = Σ (i=1..n) w_i · x_i  =  wᵀ · x
```

Die Ausgabe `h` des Perzeptrons ist das Ergebnis der Anwendung der **Aktivierungsfunktion** `f` auf die gewichtete Summe:

```text
h = f(z)
```

## Aktivierungsfunktionen

Für die Aktivierungsfunktion (oder Schwellwertfunktion) werden je nach Anwendung unterschiedliche Funktionen verwendet, wobei sich einige als generell gut anwendbar gezeigt haben.

Es konnte gezeigt werden (Glorot et al., 2011), dass die **ReLU**-Aktivierungsfunktion (*Rectified Linear Unit*, `f(z) = max(0, z)`) für tiefe KNN besser geeignet ist als die bis dahin häufig verwendeten Funktionen **Sigmoid** oder **Tangens Hyperbolicus**.

## Multilayer Perceptrons (MLP)

Das Perzeptron für sich allein ist wenig leistungsfähig. Ihre Stärke entfalten Perzeptrons, wenn sie in **mehrschichtigen Netzen** zusammengeschaltet werden. Diese mehrschichtigen Netze werden *Multilayer Perceptrons* (MLP) genannt und kann man als Urform eines künstlichen neuronalen Netzes betrachten: Eine Eingabeschicht, ein oder mehrere *Hidden Layer* und eine Ausgabeschicht.

Ein mehrschichtiges Perzeptron kann beginnend mit den Eingabeneuronen ausgewertet werden, wobei die Ausgaben einer Schicht zu Eingaben der darauffolgenden Schicht werden. Durch die Kombination verschiedener Neuronen mit **nicht-linearen Aktivierungsfunktionen** kann ein solches Netz als Approximation beliebig komplexer Funktionen dienen — KNN sind **universelle Funktionsapproximatoren**. Dazu müssen die Verbindungsgewichte `w` des Netzes angepasst bzw. erlernt werden.

## Training: Backpropagation und Evolution

Für das Training von MLP wird in den meisten Fällen ein **Gradientenabstiegsverfahren** genutzt, etwa der Backpropagation-Algorithmus.

Wie im nächsten Kapitel gezeigt wird, können aber auch **evolutionäre Algorithmen** zum Trainieren von KNN genutzt werden — sowohl für die Gewichte als auch (beim NEAT-Algorithmus) für die Topologie des Netzes. Evolutionäre Verfahren benötigen dafür keine Differenzierbarkeit und arbeiten direkt auf der Bewertung des Netzes (z. B. erreichte Punktzahl in einer Simulation).

:::note{title="Arbeitsstand des Skripts"}
Die Abschnitte „Training der Gewichte mit GA" (inkl. Enforced Sub-Populations) und „Andere direkte Kodierungen" (inkl. CMA-ES) sind im Vorlagenskript derzeit noch Platzhalter.
:::

:::quiz{src="04-01-grundlagen-knn.quiz.json"}
:::