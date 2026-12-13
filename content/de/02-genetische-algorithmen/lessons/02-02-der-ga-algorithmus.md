Der grundlegende genetische Algorithmus lässt sich als Pseudocode schreiben (nach Simon, *Evolutionary Optimization Algorithms*):

```text
Benötige: Mutationsrate p_m
Population := {NP zufällige Individuen x_i}
SOLANGE Abbruchkriterium nicht erfüllt
    Bestimme die Fitness f(x_i) jedes Individuums in der Population
    Kinder := {}
    SOLANGE |Kinder| < |Population|
        Wähle Paar (x_j, x_k) aus Population für Fortpflanzung
        Erzeuge Kinder v1, v2 aus x_j, x_k
        Kinder := Kinder ∪ {(v1, v2)}
    ENDE SOLANGE
    Mutiere zufällig Kinder mit Wahrscheinlichkeit p_m
    Population := Kinder
ENDE SOLANGE
```

Der gezeigte Algorithmus ist unspezifisch für viele verwendete Operationen — im Folgenden gehen wir auf die einzelnen Entscheidungen ein.
