## Decoder Approach

In the decoder approach, optimization is performed on a **new genotype**; decoding the genotype produces only valid solutions in the original search space.

:::note{title="Prerequisite: Knowability"}
The property *knowability* is mandatory — the constraints must be available as a mathematical formula.
:::

Example for Ω = [0, 6] × [0, 4] with the decoding:

```text
dec(x, y) = (x, y)                                   if y < 1
dec(x, y) = (4/3 · (y − 1) + (7 − y)/6 · x,  y)      if y ≥ 1
```

## Penalty Functions

Idea: **penalizing invalid individuals** in the fitness function.

If the fitness function is not executable for invalid individuals, then:

```text
f̃(x) = f(x)            if x valid
f̃(x) = f'(x)           if x invalid
```

Otherwise (fitness computable):

```text
f̃(x) = f(x)            if x valid
f̃(x) = f(x) + Penalty(x) if x invalid
```

It is important that an invalid individual is rated worse than every valid one despite the penalty: for all invalid x and valid y, `f̃(x) < max f̃(y)` holds, i.e. `f̃(y)` is superior to every invalid x`.