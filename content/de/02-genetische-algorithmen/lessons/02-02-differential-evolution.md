Der **Differential-Evolution-Algorithmus** (DE) ist ein generischer genetischer Optimierungsalgorithmus, der besonders gut mit **nichtlinearen und nicht-differenzierbaren Kostenfunktionen** arbeitet.

Wie die meisten evolutionären Algorithmen ist DE populationsbasiert und optimiert die *D*-dimensionalen Individuen der Population über mehrere Generationen hinweg:

```text
x_{i,G}   mit  i = 1..NP,  G = 1..G_max
```

So werden in jeder Generation *NP* Individuen über bis zu *G_max* Generationen hinweg optimiert. Auch DE besteht aus den Einzelschritten **Mutation, Vererbung und Selektion**, wobei die einzelnen Schritte deutliche Unterschiede zum klassischen GA aufweisen.

## Der Algorithmus

```text
Benötige: F ∈ (0, 2]     (Gewichtungsfaktor / Schrittweite)
Benötige: CR ∈ (0, 1]    (Crossover Rate)
Population := {NP zufällige Individuen x_i}
WÄHRE Abbruchkriterium nicht erfüllt
    FÜR jedes x_i
        Mutiere x_i mit F und zufällig gewählten x_r1, x_r2, x_r3 zu v_i
        Erzeuge Testvektor u_i aus v_i mit CR
        WENN f(u_i) < f(x_i)
            x_i := u_i
        ENDE WENN
    ENDE FÜR
ENDE WÄHRE
```

## Mutation

Für jede Generation wird für jedes Individuum ein Mutationsschritt durchgeführt. Aus mehreren Individuen der aktuellen Generation wird ein mutierter Vektor `v` erzeugt. Storn und Price geben in ihrem ursprünglichen DE-Artikel folgenden Mutationsschritt an:

```text
v_{i,G+1} = x_{r1,G} + F · (x_{r2,G} − x_{r3,G})
```

mit `v` als mutiertem Individuum und zufällig gewählten `r1, r2, r3 ∈ {1, 2, …, NP}` mit `r1 ≠ r2 ≠ r3 ≠ i`.

`F ∈ (0, 2]` ist ein **Gewichtungsfaktor** (oder Schrittweite), der bestimmt, mit welchem Anteil die Differenz der beiden Vektoren `r2` und `r3` in den mutierten Vektor eingeht — daher auch der Name *Differential* Evolution.

## Vererbung (Crossover)

Im Vererbungsschritt wird der mutierte Vektor `v` zusammen mit dem aktuellen Individuum `x` genutzt, um einen **Testvektor** (engl. *trial vector*) `u` zu erzeugen. Im Grunde wird zufällig entschieden, welche Parameter eines Individuums in der nächsten Generation erhalten bleiben:

- Für jeden Parameter `j` wird eine Zufallszahl `r ∈ [0,1]` gewählt.
- Wenn `r ≤ CR`, wird der Parameter aus der **Mutante** gewählt, sonst aus dem **ursprünglichen Individuum**.
- `CR ∈ [0, 1]` ist die *Crossover Rate*, einer der Hyperparameter des Algorithmus.
- Zusätzlich ist sichergestellt, dass mindestens ein Parameter aus der Mutante stammt (ein zufällig gewählter Index `j` wird immer aus `v` übernommen).

## Selektion

Der Selektionsschritt entscheidet, welches Individuum an die nächste Generation weitergegeben wird, indem es von der Kostenfunktion bewertet wird:

```text
c_x := f(x_{i,G})        (Kosten des aktuellen Individuums)
c_u := f(u_{i,G+1})      (Kosten des Testvektors)
```

Falls `c_u < c_x` wird das neue Individuum `u` an die nächste Generation weitergegeben, andernfalls bleibt `x`. Somit ist sichergestellt, dass **DE zu einer Lösung konvergiert** (im Gegensatz zum klassischen GA ohne Elitismus).

:::quiz{src="02-02-differential-evolution.quiz.json"}
:::