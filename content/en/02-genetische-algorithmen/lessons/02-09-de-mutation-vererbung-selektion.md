For each generation, a mutation step is carried out for each individual. A mutated vector `v` is generated from several individuals of the current generation. Storn and Price give the following mutation step in their original DE article:

```text
v_{i,G+1} = x_{r1,G} + F · (x_{r2,G} − x_{r3,G})
```

with `v` as the mutated individual and randomly chosen `r1, r2, r3 ∈ {1, 2, …, NP}` with `r1 ≠ r2 ≠ r3 ≠ i`.

`F ∈ (0, 2]` is a **weighting factor** (or step size) that determines what proportion of the difference between the two vectors `r2` and `r3` enters the mutated vector — hence the name *Differential* Evolution.

In the inheritance step, the mutated vector `v` is used together with the current individual `x` to generate a **trial vector** `u`. Basically, it is decided randomly which parameters of an individual are kept in the next generation:

- For each parameter `j`, a random number `r ∈ [0,1]` is chosen.
- If `r ≤ CR`, the parameter is taken from the **mutant**, otherwise from the **original individual**.
- `CR ∈ [0, 1]` is the *crossover rate*, one of the algorithm's hyperparameters.
- In addition, it is ensured that at least one parameter comes from the mutant (a randomly chosen index `j` is always taken from `v`).

The selection step decides which individual is passed on to the next generation by evaluating it with the cost function:

```text
c_x := f(x_{i,G})        (cost of the current individual)
c_u := f(u_{i,G+1})      (cost of the trial vector)
```

If `c_u < c_x`, the new individual `u` is passed on to the next generation, otherwise `x` remains. This ensures that **DE converges to a solution** (in contrast to the classical GA without elitism).