The evaluation of the fitness function has a significant influence on the performance of a GA — it is the application-specific part of the algorithm. The function evaluates the suitability of a solution candidate and returns a fitness value:

- If the problem is formulated as a **minimization problem**, one speaks of a **cost function**.
- For **maximization**, one speaks of a **fitness function**.

Both are *objective functions*:

```text
min_x f(x)  ⇒  f is a cost function or objective function
max_x f(x)  ⇒  f is a fitness function or objective function
```