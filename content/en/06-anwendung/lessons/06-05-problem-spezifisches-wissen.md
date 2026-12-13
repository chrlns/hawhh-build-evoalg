## Global optimizer, but not blind

EAs are **global optimizers** and do not need a model of the problem. Nevertheless, it can be advantageous to take **problem-specific information** into account, for example:

- the size of the search space,
- boundary conditions (compare [Boundary Conditions](05-01-randbedingungen.html)).

## Local Search Strategies

Local search strategies can improve the result:

- The **EA searches coarsely** (global search).
- A **problem-specific (local) algorithm does the fine-tuning**.

Use the knowledge you have about the problem!