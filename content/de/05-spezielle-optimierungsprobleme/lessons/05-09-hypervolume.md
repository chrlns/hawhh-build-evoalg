Wie gut ist eine Annäherung an die Pareto-Front? Ein Kriterium dafür ist das **Hypervolume**.

Gegeben sind m Punkte der angenäherten Pareto-Front P_f mit k-dimensionalen Funktionswerten f(x_j). Dann gilt:

```text
S(P_f) = Σ (j=1..m)  Π (i=1..k)  f_i(x_j)
```

Bei einem Minimierungsproblem: **je kleiner das Hypervolume, desto besser** die Annäherung an die Pareto-Front.

Beispiel: P_f = {[1, 5], [2, 3], [5, 1]} → 1·5 + 2·3 + 5·1 = 5 + 6 + 5 = **16**.

## Verbesserungen

- Problem: Was ist bei m = 0? Mehr Punkte = schlechter?
- Verbesserung 1: Hypervolume **mit der Anzahl der Punkte normalisieren**.
- Verbesserung 2: Hypervolume bezüglich eines anderen **Referenzpunktes r** bestimmen — bei Minimierungsproblemen wird dann das Hypervolume **maximiert**.
