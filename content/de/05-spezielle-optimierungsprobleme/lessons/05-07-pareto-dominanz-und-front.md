## Pareto-Dominanz

Ein Individuum B **dominiert** ein Individuum A, wenn es bezüglich mindestens einer Bewertungsfunktion besser ist als A und sonst nicht schlechter.

Formal:

```text
B >dom A  ⟺  für alle 1 ≤ i ≤ k: F_i(B.G) ≥ F_i(A.G)
           und  es gibt ein 1 ≤ i ≤ k: F_i(B.G) > F_i(A.G)
```

## Pareto-Front

Umgekehrt formulieren wir die Menge der **nicht-dominierten Lösungskandidaten**:

```text
nichtdom(P) := { A ∈ P | für alle B ∈ P gilt: nicht (B >dom A) }
```

:::figure{src="pareto-front.svg" alt="Pareto-Front: nicht dominierte Lösungen im Zweikriterienraum; dominierte Lösungen liegen in der dominierten Region"}
:::

- *nichtdom(Ω)* nennen wir die **Pareto-Front**.
- Mehrzieloptimierung heißt: einen „vernünftigen" Lösungskandidaten **auf der Pareto-Front** finden.
