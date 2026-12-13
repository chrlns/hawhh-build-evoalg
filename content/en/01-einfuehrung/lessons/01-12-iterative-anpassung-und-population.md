As was seen on the [hill climbing algorithm](01-07-bergsteiger-metapher.html) page, the search for the target runs in small, independent steps. After each step, it is checked if necessary whether we are still on the right path, and the direction is possibly adjusted. We call this step-by-step procedure **iterative**.

We find this principle in biology as well: the perfect organism does not arise suddenly; instead, with small adaptations in each new generation (i.e. the iteration step), adaptation to the changing environment is achieved.

:::note{title="Current example"}
Since we humans are changing the planet so strongly through our industrial influences, it can happen in some ecosystems that the living beings no longer manage to adapt to the disruptive changes through smaller adaptations. The consequence: individual species and thus entire ecosystems die out.
:::

Just as populations of living beings compete in nature, EAs also use multiple solution candidates at the same time. We usually use a set of solution candidates (called the **population**) that optimizes over the iterations of the algorithm.