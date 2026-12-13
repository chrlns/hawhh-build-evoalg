Since the development (or better: discovery) of the first EAs in the 1960s, four fundamental variants have crystallized out — the classical evolutionary algorithms:

| Variant | English | Chapter |
| --- | --- | --- |
| Genetic algorithms (GA) | genetic algorithms | [Chapter 2](02-02-der-ga-algorithmus.html) |
| Evolutionary programming (EP) | evolutionary programming | [Chapter 3](03-01-definition-eines-endlichen-automaten.html) |
| Evolutionary strategies (ES) | evolutionary strategies | (follows) |
| Genetic programming (GP) | genetic programming | (follows) |

Building on these, further and more complex variants exist, e.g. **Differential Evolution** (see [Section 2.2](02-08-differential-evolution.html)), **Ant Colony Optimization**, and **Particle Swarm Optimization**. In addition, there are EAs for topology generation and for training artificial neural networks — *neuroevolution* (see [Chapter 4](04-01-perzeptron.html)).

:::note{title="Terms"}
The term *evolutionary algorithms* is used here as an overarching category. One synonym sometimes used (especially in English) is *Evolutionary Computation* (EC). EC and EA are an essential subfield of *Computational Intelligence* (CI) and of artificial intelligence (AI).
:::

The first EAs were designed to investigate biological adaptation processes or to create artificial intelligence through simulated evolution. However, it quickly became clear that EAs are also suitable for solving **optimization problems**. Typical is the optimization or approximate determination of functions or function parameters; one then also speaks of *optimizing EAs*.