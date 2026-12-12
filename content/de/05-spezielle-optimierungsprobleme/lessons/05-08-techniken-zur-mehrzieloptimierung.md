Der naive Ansatz — einzelne Zielfunktionen nacheinander zu optimieren — ist oft nicht sinnvoll. Typische Ansätze:

## Modifikation der Bewertungsfunktion (aggregierende Verfahren)

- Entscheidung über die Wichtigkeit der einzelnen Zielfunktionen über **Gewichtungsfaktoren η_i**.
- Beispiel **Linearkombination**: `f(x) = Σ f_i(x) · η_i`
- Nachteil: Die Gewichtungsfaktoren sind schwierig auszutarieren, da wir den Verlauf der Pareto-Front vorab nicht kennen.

## Mini-Max-Methode

Idee: Konzentration auf die Zielfunktion, die den derzeit **höchsten Funktionswert** hat (am weitesten von einem Minimum entfernt):

```text
f(x) = max über i von f_i(x)
```

Zur Normierung mit Gewichtungsfaktoren und Zielwert y_i*:

```text
f(x) = max über i von η_i · |f_i(x) − y_i*|
```

## Erzeugung nahe der Pareto-Front

- Einfacher Ansatz: mehrfache Optimierung mit unterschiedlich gewichteten Zielfunktionen, z. B. `f(x) = η · f₁(x) + (1 − η) · f₂(x)`.
- Nachteil: funktioniert nur gut für **konvexe** Form der Pareto-Front (konvex = nach außen gewölbt).
- Verbesserung: der **VEGA-Algorithmus** (*Vector Evaluated Genetic Algorithm*): fitnessbasierte Selektion, aber jeweils nur auf **eine** Fitnessfunktion — für jede der k Kriterien werden k Individuen nach der entsprechenden Funktion gewählt, dann werden die üblichen genetischen Operatoren angewendet. Nachteil: Die Selektion bevorzugt Extremstellen.
