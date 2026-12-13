The naive approach — optimizing individual objective functions one after another — is often not sensible. Typical approaches:

## Modification of the Evaluation Function (aggregating methods)

- Decision about the importance of the individual objective functions via **weighting factors η_i**.
- Example **linear combination**: `f(x) = Σ f_i(x) · η_i`
- Disadvantage: The weighting factors are difficult to tune, since we do not know the shape of the Pareto front in advance.

## Mini-Max Method

Idea: concentration on the objective function that currently has the **highest function value** (furthest from a minimum):

```text
f(x) = max over i of f_i(x)
```

For normalization with weighting factors and target value y_i*:

```text
f(x) = max over i of η_i · |f_i(x) − y_i*|
```

## Generating Solutions Near the Pareto Front

- Simple approach: multiple optimizations with differently weighted objective functions, e.g. `f(x) = η · f₁(x) + (1 − η) · f₂(x)`.
- Disadvantage: works well only for a **convex** Pareto front (convex = bulging outward).
- Improvement: the **VEGA algorithm** (*Vector Evaluated Genetic Algorithm*): fitness-based selection, but each time based on only **one** fitness function — for each of the k criteria, k individuals are selected according to the corresponding function, then the usual genetic operators are applied. Disadvantage: the selection favors extreme points.