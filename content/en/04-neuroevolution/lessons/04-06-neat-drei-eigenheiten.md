### 1. Minimal Topology (Complexification)

NEAT initially initializes the population with the smallest possible complexity: at the beginning, the ANNs have only one input and one output layer, whose number of neurons is determined by the use case. The algorithm **adds new neurons and connections in its mutation step**, so that more complex and different individuals emerge with each generation. This principle is called **complexification**.

### 2. Tracking Topology Changes (Innovation Numbers)

When different topologies — i.e. different numbers of connections and neurons — are evolved, the question arises of how related gene segments can be combined in a one-dimensional vector. NEAT solves this problem with a global **innovation number**, which is assigned to every newly added gene. The number is also **inherited**, so that matching genes can be found in the offspring for merging (crossover). The number of matching genes also determines the similarity between individuals.

### 3. Species

When ANNs mutate in NEAT and their complexity increases, it is likely that the fitness **first decreases** before the weights have been trained on the new topology. To prevent mutated individuals from being displaced by simpler competitors because of their initial weakness, NEAT introduces the concept of **species**:

- If individuals are very similar to one another (very similar genome), they are grouped into a species.
- Inheritance and selection take place only **within a species**.
- This ensures that topologically different individuals do not displace one another, but only weaker members of their own species.

With this concept, **coevolution** is possible in NEAT: the parallel optimization of different solution approaches over many generations.