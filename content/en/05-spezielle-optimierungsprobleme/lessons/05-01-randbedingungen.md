**Constraints** additionally restrict the range of possible solutions. They are an additional criterion, alongside the evaluation function `f`, used to judge solution candidates.

For a given search space Ω, a constraint is at least a function of the form:

```text
rand: Ω → {true, false}
```

Why "at least"? Because there can also be constraint functions that indicate *how badly* the constraint was violated.

## Hard and Soft Constraints

- **Hard constraint**: must be fulfilled → individuals that do not satisfy it are often **invalid**.
- **Soft constraint**: should be fulfilled → individuals that do not satisfy it are still **valid**.

## Example: Industrial Plant

A utilization schedule for machines is to be optimized — which machine produces what and when?

- *Hard constraint*: The order must be maintained, e.g. drill the screw holes first and only then assemble the screws.
- *Soft constraint*: The idle time of each machine should be below 10 minutes.