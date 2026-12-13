Let us depart from the hill climber image and formulate the algorithm in general terms. Let `f` be a **unimodal** function with `f: ℝⁿ → ℝ`, for which an `x` is sought such that `f(x)` becomes minimal. We formulate the problem as a minimization problem: min<sub>x</sub> `f(x)` — intuitively, we are not looking for the summit, but for the deepest valley.

The *steepest descent hill climbing* variant takes a small random step in the range ±ε in each dimension and chooses the direction of the steepest descent:

```text
x₀ := x ∈ ℝⁿ
ε    := small step size
WHILE termination condition not reached
    FOR q in [1, n]           // small step in each direction
        ξ ~ U(−ε, ε)          // random small step size
        x_q := x₀
        x_q[q] := x_q[q] + ξ
    END FOR
    x* := ARGMIN over all x_q of f(x_q)   // steepest descent
    IF f(x*) < f(x₀)
        x₀ := x*               // descent direction found
    ELSE
        Abort: (local) minimum reached
        x₀ could be randomly reset to continue elsewhere
    END IF
END WHILE
```

The heuristic lies in the choice of the **step size** ε: very small steps reach the minimum more precisely, but require many iterations. Steps that are too large may jump past the target, but come closer to the minimum faster. Numerous improvements are possible, e.g. a dynamic adjustment of the step size or the random selection of individual dimensions.