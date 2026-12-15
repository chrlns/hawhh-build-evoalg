## Pareto Dominance

An individual B **dominates** an individual A if it is better than A with respect to at least one evaluation function and no worse in the others.

Formally:

```text
B >dom A  ⟺  for all 1 ≤ i ≤ k: F_i(B.G) ≥ F_i(A.G)
           and  there is a 1 ≤ i ≤ k: F_i(B.G) > F_i(A.G)
```

## Pareto Front

Conversely, we formulate the set of **non-dominated solution candidates**:

```text
nondom(P) := { A ∈ P | for all B ∈ P: not (B >dom A) }
```

:::figure{src="pareto-front.svg" alt="Pareto front: non-dominated solutions in the two-objective space; dominated solutions lie in the dominated region"}
:::

- We call *nondom(Ω)* the **Pareto front**.
- Multi-objective optimization means: finding a "sensible" solution candidate **on the Pareto front**.
