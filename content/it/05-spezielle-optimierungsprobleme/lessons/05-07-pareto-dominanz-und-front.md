## Dominanza di Pareto

Un individuo B **domina** un individuo A, se è migliore di A rispetto ad almeno una funzione di valutazione e negli altri non è peggiore.

Formalmente:

```text
B >dom A  ⟺  per tutti 1 ≤ i ≤ k: F_i(B.G) ≥ F_i(A.G)
           e  esiste un 1 ≤ i ≤ k: F_i(B.G) > F_i(A.G)
```

## Fronte di Pareto

All'inverso, formuliamo l'insieme dei **candidati soluzione non dominati**:

```text
nichtdom(P) := { A ∈ P | per tutti B ∈ P vale: non (B >dom A) }
```

:::figure{src="pareto-front.svg" alt="Fronte di Pareto: soluzioni non dominanti nello spazio a due obiettivi; le soluzioni dominate si trovano nella regione dominata"}
:::

- *nichtdom(Ω)* lo chiamiamo la **fronte di Pareto**.
- Ottimizzazione multiobiettivo significa: trovare un candidato soluzione "ragionevole" **sulla fronte di Pareto**.
