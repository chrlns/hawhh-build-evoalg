## Evaluation by Test Cases

For many problems, no generally valid evaluation function can be determined at all.

Example: for a city, the timing of traffic lights is to be set so that waiting times are low in all traffic situations. Data from various traffic situations is available, on the basis of which several cycles are simulated.

- Intuitive approach: we restrict ourselves to **test cases**.
- Problem: the EA optimizes on the test cases → **no generalization!**

## Co-evolutionary Algorithm

- Population P^(L) of **solution candidates** and population P^(T) of **test cases**.
- In each test, an individual is evaluated with respect to a test case.
- Let x ∈ [0, 1] be the evaluation of an individual with respect to a test — then **1 − x is the evaluation of the test**.
- The last v evaluations are stored in the individual and test case → **averaging**.
- Fitness-based selection of individual and test.

This creates mutual pressure and adaptation on both sides — a typical pattern in real evolutionary processes.