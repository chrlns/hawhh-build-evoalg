## EA sind stochastische Algorithmen

Evolutionäre Algorithmen sind abhängig von Zufallszahlen — **jeder Durchlauf ist anders**.

- Auch bei kleiner (aber größer als 0) Erfolgswahrscheinlichkeit ist so etwas möglich: 10-mal Fehlschläge, dann beim 11. Versuch Erfolg!
- **Kontrollieren Sie den Zufall!**

## Fester Seed beim Debugging

Beim Debugging des Codes sollten Sie einen **festen Seed** für den Zufallsgenerator (RNG) setzen.

- Mit festem Seed wiederholt jeder Durchlauf exakt dieselbe Entwicklung.
- So können Sie unterscheiden, ob schlechte Ergebnisse vom Algorithmus stammen oder vom Pech bei den Zufallszahlen.

:::note{title="Achtung"}
Ergebnisse, die nur mit einem einzigen (zufälligen) Durchlauf erzielt wurden, sind fast wertlos — vergleichen Sie immer mehrere Durchläufe (siehe [Monte-Carlo-Simulation](06-10-monte-carlo-simulation.html)).
:::
