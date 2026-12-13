Nature occasionally (involuntarily) makes errors when copying the genetic code: the DNA is not copied perfectly, and the copy sometimes contains smaller errors — so-called **mutations**. Mutations can affect the organism, both positively and negatively:

- Negative mutations turn out to be disadvantageous compared to non-mutated variants (e.g. with regard to reproductive capability or camouflage properties).
- Positive mutations create a survival advantage and prevail. Bacteria manage, for example, to adapt to antibiotics relatively quickly this way: only bacteria with a beneficial mutation survive the treatment and are resistant.

In nature, an **implicit selection** takes place by means of survival; this selection forms the basis for the next generation.

EAs use mutation as an important step to bring **variation** into the population: smaller random changes to individual dimensions of a possible solution bring the heuristic into the EAs. In contrast, selection in EAs happens **explicitly**: by evaluating the individuals with the objective function, the EA can decide which solution candidates are weeded out and which are carried over into the next generation. However, the survival of the best candidates is not a must — EAs can also reach their goal with recombination and inheritance alone.

In nature, successful organisms manage to mate (with sexual reproduction) or to survive long enough to produce offspring (e.g. bacteria). In doing so, the genetic code of the parents is kept or **combined** to produce an adapted genome for the offspring.

EAs use this principle as well. The idea: individuals that are already quite close to the solution being sought (based on the result of the fitness function) can be **combined** in order to get even closer to the optimum.