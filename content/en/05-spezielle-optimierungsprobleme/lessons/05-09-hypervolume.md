How good is an approximation of the Pareto front? One criterion for this is the **hypervolume**.

Given m points of the approximated Pareto front P_f with k-dimensional function values f(x_j). Then:

```text
S(P_f) = Σ (j=1..m)  Π (i=1..k)  f_i(x_j)
```

For a minimization problem: **the smaller the hypervolume, the better** the approximation of the Pareto front.

Example: P_f = {[1, 5], [2, 3], [5, 1]} → 1·5 + 2·3 + 5·1 = 5 + 6 + 5 = **16**.

## Improvements

- Problem: What about m = 0? More points = worse?
- Improvement 1: **normalize the hypervolume by the number of points**.
- Improvement 2: determine the hypervolume with respect to a different **reference point r** — for minimization problems the hypervolume is then **maximized**.