The basic genetic algorithm can be written as pseudocode (after Simon, *Evolutionary Optimization Algorithms*):

```text
Require: mutation rate p_m
Population := {NP random individuals x_i}
WHILE termination criterion not met
    Determine the fitness f(x_i) of every individual in the population
    Kinder := {}
    WHILE |Kinder| < |Population|
        Select pair (x_j, x_k) from population for reproduction
        Generate children v1, v2 from x_j, x_k
        Kinder := Kinder ∪ {(v1, v2)}
    END WHILE
    Randomly mutate children with probability p_m
    Population := Kinder
END WHILE
```

:::figure{src="ga-ablauf.svg" alt="The genetic algorithm: initialize the population, evaluate fitness, select, recombine, mutate — until the stop criterion is met"}
:::

The algorithm shown is unspecific with regard to many of the operations used — in the following, we will discuss the individual decisions in detail.
