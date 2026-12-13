## The No-Free-Lunch Theorem

> "All optimization algorithms perform equally well when averaged over all possible problems."
> — Wolpert and Macready, 1997

So why bother thinking about optimization algorithms at all?

- For **certain problems**, algorithm A can be better than algorithm B.
- General statements like "Algorithm C is the best EA" are difficult.
- Is DE, for example, better than random guessing (Random Search)? The NFL theorem says: on average **no**! However, DE **can** be better for certain problems — perhaps even for the ones we are typically interested in.
- So there is no algorithm that is better than every other algorithm for **all** optimization problems. But there is an algorithm that is better for a **defined subset** of problems.
- Our task: **to find EAs that work well on a defined set of optimization problems.**

## Delimiting Statements Correctly

Anyone who tests algorithms only on a subset of problems may make statements **only about that subset**:

- **Not** like this: "We see, therefore, that A is better than B for function optimization."
- Rather **like** this: "We see, therefore, that A is better than B for optimizing the functions examined in this work."