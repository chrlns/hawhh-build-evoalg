:::note{title="Unimodal? — Practice is multimodal"}
Very simple functions with only one extremum (unimodal) rarely occur in practice. Usually we want to investigate **multimodal** functions, which have several extrema. This is where hill climbing reaches its limits: by principle it chooses the nearest minimum because of the local search strategy.
:::

Figure: The Fletcher-Powell function is an example of a multimodal test function with many local minima.

![Fletcher-Powell function, three-dimensional representation with many local minima](../assets/media/fletcher_powell.png)

Back to the hill climber image: let us assume the hill climbers are not on their own, but in a larger group. Ideally, they all jump out by parachute, evenly distributed over the entire mountain range. If each then runs the hill climbing algorithm on their own, they land (provided there are several mountains) on different summits. At the end, they only compare their altimeter readings.

Transferred to algorithms: we do not start with a single (random) starting point, but with several start points distributed as evenly as possible over the entire search space. These points in the search space are called **individuals** (or, more mathematically, *solution candidates*) in analogy to biology, and their set the **population**. EAs combine the basic principle of iterative solution adaptation with the idea of the population — we will say more about this in the [fundamental principles](01-12-iterative-anpassung-und-population.html) shortly.