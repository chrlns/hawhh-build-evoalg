## Dominação de Pareto

Um indivíduo B **domina** um indivíduo A se, em pelo menos uma função de avaliação, ele for melhor do que A e nas demais não for pior.

Formalmente:

```text
B >dom A  ⟺  para todo 1 ≤ i ≤ k: F_i(B.G) ≥ F_i(A.G)
           e  existe um 1 ≤ i ≤ k: F_i(B.G) > F_i(A.G)
```

## Fronteira de Pareto

Inversamente, formulamos o conjunto dos **candidatos a solução não dominados**:

```text
nichtdom(P) := { A ∈ P | para todo B ∈ P vale: não (B >dom A) }
```

:::figure{src="pareto-front.svg" alt="Fronteira de Pareto: soluções não dominadas no espaço de dois objetivos; as soluções dominadas ficam na região dominada"}
:::

- *nichtdom(Ω)* chamamos de **fronteira de Pareto**.
- Otimização multiobjetivo significa: encontrar um candidato a solução "razoável" **na fronteira de Pareto**.
