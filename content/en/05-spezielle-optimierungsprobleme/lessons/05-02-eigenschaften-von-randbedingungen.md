Before choosing a treatment method, one should check the constraints for five properties:

- a) **Gradability**: Is the constraint a boolean condition? Or can we determine the **degree of violation**?
- b) **Evaluability**: Can the evaluation function be computed at all for an invalid individual?
- c) **Effort/Difficulty**: How laborious is it to find a valid individual?
- d) **Repairability**: Can an invalid individual be modified and made valid?
- e) **Knowability**: Is the boundary between valid and invalid individuals known (in advance)?

:::note{title="Why this matters"}
These properties determine the sensible choice of method: only what is repairable can be genetically repaired; only what is gradable allows a penalizing evaluation; the decoder approach requires knowability.
:::