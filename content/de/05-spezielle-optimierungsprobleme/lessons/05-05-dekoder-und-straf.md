## Dekoder-Ansatz

Beim Dekoder-Ansatz wird auf einem **neuen Genotyp** optimiert; die Dekodierung des Genotyps erzeugt ausschließlich gültige Lösungen im ursprünglichen Suchraum.

:::note{title="Voraussetzung: Bekanntheit"}
Die Eigenschaft *Bekanntheit* ist zwingend — die Randbedingungen müssen als mathematische Formel vorliegen.
:::

Beispiel für Ω = [0, 6] × [0, 4] mit der Dekodierung:

```text
dec(x, y) = (x, y)                                   falls y < 1
dec(x, y) = (4/3 · (y − 1) + (7 − y)/6 · x,  y)      falls y ≥ 1
```

## Straffunktionen

Idee: **Bestrafung ungültiger Individuen** in der Fitness-Funktion.

Ist die Fitness-Funktion für ungültige Individuen nicht ausführbar, dann:

```text
f̃(x) = f(x)            falls x gültig
f̃(x) = f'(x)           falls x ungültig
```

Sonst (Fitness berechenbar):

```text
f̃(x) = f(x)            falls x gültig
f̃(x) = f(x) + Straf(x) falls x ungültig
```

Wichtig ist, dass ein ungültiges Individuum trotz Strafe schlechter bewertet wird als jedes gültige: für alle ungültigen x und gültigen y gilt `f̃(x) < max f̃(y)` bzw. `f̃(y) ist jedem ungültigen x überlegen`.
