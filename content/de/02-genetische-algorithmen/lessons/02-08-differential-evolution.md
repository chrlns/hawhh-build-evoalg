Der **Differential-Evolution-Algorithmus** (DE) ist ein generischer genetischer Optimierungsalgorithmus, der besonders gut mit **nichtlinearen und nicht-differenzierbaren Kostenfunktionen** arbeitet.

Wie die meisten evolutionären Algorithmen ist DE populationsbasiert und optimiert die *D*-dimensionalen Individuen der Population über mehrere Generationen hinweg:

```text
x_{i,G}   mit  i = 1..NP,  G = 1..G_max
```

So werden in jeder Generation *NP* Individuen über bis zu *G_max* Generationen hinweg optimiert. Auch DE besteht aus den Einzelschritten **Mutation, Vererbung und Selektion**, wobei die einzelnen Schritte deutliche Unterschiede zum klassischen GA aufweisen.

```text
Benötige: F ∈ (0, 2]     (Gewichtungsfaktor / Schrittweite)
Benötige: CR ∈ (0, 1]    (Crossover Rate)
Population := {NP zufällige Individuen x_i}
SOLANGE Abbruchkriterium nicht erfüllt
    FÜR jedes x_i
        Mutiere x_i mit F und zufällig gewählten x_r1, x_r2, x_r3 zu v_i
        Erzeuge Testvektor u_i aus v_i mit CR
        WENN f(u_i) < f(x_i)
            x_i := u_i
        ENDE WENN
    ENDE FÜR
ENDE SOLANGE
```
