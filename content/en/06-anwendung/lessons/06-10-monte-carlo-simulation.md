## A Single Run Is Not Enough!

If you compare two algorithms based on single runs (for example, the cost of the best individual per generation), the statement is **not correct** — because of the stochastic nature of EAs, every run is different.

**Monte-Carlo simulation**: The experiment is repeated *n* times with **new random numbers**. Only then can algorithms be meaningfully compared.

## Comparison Metrics

From the *n* repetitions, among other things, one can determine:

- **Arithmetic mean**
- **Variance**
- **Best Case**
- **Worst Case**

## Success Rate

The success rate measures the percentage of successful simulations in which a value below a **threshold** is found.

- The (arbitrary) choice of the threshold and the number of runs **influences** the success rate.
- An unrealistically large number of runs is required to obtain a reliable estimate.
- The success rate alone provides **no sufficient insight** and should be supplemented with other metrics.

## Random Numbers

- Understanding random number generators is crucial for valid EA simulation results.
- The random number generator influences the performance of the EA. However: the quality of the random number generator **does not necessarily correlate** with the quality of the EA solution — this depends on the problem and the algorithm.
- Most random numbers are **pseudo-random** and are generated with deterministic algorithms. (Are EAs then really stochastic algorithms?)