## EAs Are Stochastic Algorithms

Evolutionary algorithms depend on random numbers — **every run is different**.

- Even with a small (but greater than 0) success probability, something like this is possible: 10 failures in a row, then success on the 11th attempt!
- **Control the randomness!**

## Fixed Seed When Debugging

When debugging the code, you should set a **fixed seed** for the random number generator (RNG).

- With a fixed seed, every run repeats exactly the same development.
- This lets you distinguish whether poor results come from the algorithm or from bad luck with the random numbers.

:::note{title="Attention"}
Results achieved with only a single (random) run are almost worthless — always compare multiple runs (see [Monte-Carlo Simulation](06-10-monte-carlo-simulation.html)).
:::