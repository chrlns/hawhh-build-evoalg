So far, we assumed that the fitness function is well-defined. **That does not have to be the case!** Approximate evaluations arise or become necessary when:

- the fitness function **is noisy**,
- solutions are **time-dependent or unstable**,
- the **computation is too expensive**.

## Noisy Fitness Function

Example engine test bench: the consumption is determined from the fuel weight before/after the test; exhaust gas analysis (CO, CO₂) is more laborious. Common when processing **measurement values** — every sensor is more or less noisy (random processes).

Fundamental question: is the individual really that good/bad, or only due to random influences?

**Remedy**: the individual is **evaluated multiple times at different points in time and the fitness value is averaged**.

## Stable Solutions

Sometimes a suboptimal but **more stable** solution is preferable (example car routing: the slightly longer route instead of the shorter, congestion-prone one). In the algorithm, artificial noise can be used to test for stable solutions.

## Time-Consuming Evaluations

The fitness function is critical for the performance of an EA — especially if it is extremely expensive or based on a real application. What to do?

- Use EAs that require **as few fitness evaluations as possible** (e.g. evolution strategies).
- Use a **cache** for individuals that have already been evaluated.
- Use a **model** that approximates the actual fitness function (model-based fitness evaluation: M(x) ≈ F(x), with regular model updates from real evaluations).