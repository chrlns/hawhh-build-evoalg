Für jede Generation wird für jedes Individuum ein Mutationsschritt durchgeführt. Aus mehreren Individuen der aktuellen Generation wird ein mutierter Vektor `v` erzeugt. Storn und Price geben in ihrem ursprünglichen DE-Artikel folgenden Mutationsschritt an:

```text
v_{i,G+1} = x_{r1,G} + F · (x_{r2,G} − x_{r3,G})
```

mit `v` als mutiertem Individuum und zufällig gewählten `r1, r2, r3 ∈ {1, 2, …, NP}` mit `r1 ≠ r2 ≠ r3 ≠ i`.

`F ∈ (0, 2]` ist ein **Gewichtungsfaktor** (oder Schrittweite), der bestimmt, mit welchem Anteil die Differenz der beiden Vektoren `r2` und `r3` in den mutierten Vektor eingeht — daher auch der Name *Differential* Evolution.

Im Vererbungsschritt wird der mutierte Vektor `v` zusammen mit dem aktuellen Individuum `x` genutzt, um einen **Testvektor** (engl. *trial vector*) `u` zu erzeugen. Im Grunde wird zufällig entschieden, welche Parameter eines Individuums in der nächsten Generation erhalten bleiben:

- Für jeden Parameter `j` wird eine Zufallszahl `r ∈ [0,1]` gewählt.
- Wenn `r ≤ CR`, wird der Parameter aus der **Mutante** gewählt, sonst aus dem **ursprünglichen Individuum**.
- `CR ∈ [0, 1]` ist die *Crossover Rate*, einer der Hyperparameter des Algorithmus.
- Zusätzlich ist sichergestellt, dass mindestens ein Parameter aus der Mutante stammt (ein zufällig gewählter Index `j` wird immer aus `v` übernommen).

Der Selektionsschritt entscheidet, welches Individuum an die nächste Generation weitergegeben wird, indem es von der Kostenfunktion bewertet wird:

```text
c_x := f(x_{i,G})        (Kosten des aktuellen Individuums)
c_u := f(u_{i,G+1})      (Kosten des Testvektors)
```

Falls `c_u < c_x` wird das neue Individuum `u` an die nächste Generation weitergegeben, andernfalls bleibt `x`. Somit ist sichergestellt, dass **DE zu einer Lösung konvergiert** (im Gegensatz zum klassischen GA ohne Elitismus).
