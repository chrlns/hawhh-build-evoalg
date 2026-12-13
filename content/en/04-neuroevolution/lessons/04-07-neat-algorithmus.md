```text
Population := {NP random individuals, only nodes for input and output}
WHILE termination criterion not met
    Determine the fitness of each individual in the population
    Remove individuals with fitness = 0
    Divide population into species
    Select best individuals as elite
    Produce offspring
    Mutation: randomly add neuron genes or connection genes
END WHILE
```

In detail:

- From each individual (genotype) an evaluable ANN is generated and evaluated against the test data set. If the fitness is minimal (fitness = 0), the individual is removed.
- The population is divided into different species based on a distance measure and a threshold value. At the beginning, the entire population belongs to one species and diversifies over the course of the algorithm.
- The best individuals of a species are protected as elite for the next generation.
- Within each species, offspring are produced — the species concept ensures that only **compatible individuals are recombined**.
- At the end, neuron or connection genes are randomly inserted into the genomes. The temporarily generated ANNs are discarded; only the genotype survives over one generation run.

:::note{title="Status of the script draft"}
The sections "Indirect Encodings" (e.g. Cellular Encoding, HyperNEAT, L-system-based embryogeny) are currently still placeholders in the template script.
:::