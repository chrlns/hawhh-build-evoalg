Quanto è buona un'approssimazione della fronte di Pareto? Un criterio a ciò è l'**hypervolume**.

Siano dati m punti della fronte di Pareto approssimata P_f con valori di funzione k-dimensionali f(x_j). Allora vale:

```text
S(P_f) = Σ (j=1..m)  Π (i=1..k)  f_i(x_j)
```

In un problema di minimizzazione: **minore è l'hypervolume, migliore** è l'approssimazione alla fronte di Pareto.

Esempio: P_f = {[1, 5], [2, 3], [5, 1]} → 1·5 + 2·3 + 5·1 = 5 + 6 + 5 = **16**.

## Miglioramenti

- Problema: che cosa succede con m = 0? Più punti = peggiore?
- Miglioramento 1: **normalizzare l'hypervolume con il numero dei punti**.
- Miglioramento 2: determinare l'hypervolume rispetto a un altro **punto di riferimento r** — nei problemi di minimizzazione viene allora **massimizzato** l'hypervolume.