**Restrictive methods** optimize over the entire search space Ω, but take additional measures to prevent invalid individuals — by removing them, converting them into valid individuals, or using modified operators.

## Culling

Invalid individuals are **removed from the population directly after they are generated**.

## Genetic Repair

If the individuals are repairable, they are **modified until they are valid**.

## Method of Valid Individuals

- The initial population is generated exclusively from valid individuals.
- The genetic operators (crossover and mutation) are chosen so that they produce only valid individuals.