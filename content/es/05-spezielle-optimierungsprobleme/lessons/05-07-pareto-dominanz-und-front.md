## Dominancia de Pareto

Un individuo B **domina** a un individuo A si respecto a al menos una función de evaluación es mejor que A y en las demás no es peor.

Formalmente:

```text
B >dom A  ⟺  para todo 1 ≤ i ≤ k: F_i(B.G) ≥ F_i(A.G)
           y  existe un 1 ≤ i ≤ k: F_i(B.G) > F_i(A.G)
```

## Frente de Pareto

A la inversa, formulamos el conjunto de los **candidatos a solución no dominados**:

```text
nichtdom(P) := { A ∈ P | para todo B ∈ P se cumple: no (B >dom A) }
```

:::figure{src="pareto-front.svg" alt="Frente de Pareto: soluciones no dominadas en el espacio de dos objetivos; las soluciones dominadas se hallan en la región dominada"}
:::

- A *nichtdom(Ω)* lo llamamos el **frente de Pareto**.
- La optimización multiobjetivo significa: encontrar un candidato a solución "razonable" **en el frente de Pareto**.
