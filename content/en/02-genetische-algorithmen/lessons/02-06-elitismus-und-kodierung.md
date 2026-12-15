In the basic form of the algorithm, the set of new children becomes the population of the next generation — in this form, no solution from the parent generation "survives." In EAs, the concept of **elitism** exists: the part of the parent generation with the highest fitness is carried over into the new generation **without change** (correspondingly fewer children are generated). This ensures that already very good solutions are not lost.

:::figure{src="elitismus.svg" alt="Elitism: the fittest individual of the parent generation passes into the next generation unchanged"}
:::

:::note{title="Why elitism is necessary"}
Elitism is essential for the GA to converge reliably to a solution — otherwise it behaves more like a "random walk."
:::

The GAs described here use a **direct encoding**: the encoded "genome" is also the actual solution. In nature, genes (genotype) are translated by RNA into proteins (phenotype). This principle is also known in GAs — e.g. when evolving a KNN, as will be shown later using the [NEAT algorithm](04-05-neat-grundlagen.html) as an example.
