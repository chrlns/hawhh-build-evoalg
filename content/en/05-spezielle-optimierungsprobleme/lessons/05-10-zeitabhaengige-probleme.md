Common in practice: the **optimum shifts depending on time**.

Example: the optimal route for a car trip changes over time, e.g. due to traffic jams.

## Characteristics of the Changes

How can the optimum change?

- **No change** → static as before.
- **Slowly drifting movement** → the optimum shifts linearly by a small difference per time unit.
- **Rotating movement** → the optimum rotates around a certain point.
- **Fast movements**.
- **Abrupt, large changes** → the optimum jumps around in the search space.

## Adaptation Options

- **Changing value range**: the value range of the fitness function changes.
- **Implicit memory**: concept of diploidy (double set of chromosomes) — a trait is present in the genotype but is not expressed in the phenotype (recessive).
- **Restricted mating**: children should, for example, stay closer to the region of their parents in order to promote a certain convergence.
- **Local variation**: mutation preferentially produces local changes.