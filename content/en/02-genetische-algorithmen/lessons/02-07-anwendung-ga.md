Implement the basic algorithm from [The GA algorithm](02-02-der-ga-algorithmus.html) interactively: this mini genetic algorithm minimizes the sphere function `f(x) = x₁² + x₂²` on a vector of real values.

The code is deliberately compact: random initialization, fitness-proportional selection, element-wise recombination, mutation with rate `pM`, and **elitism** (the best individual survives unchanged).

:::runnable{lang="js"}
// Mini-GA on f(x) = x1^2 + x2^2  (elitism active)
function f(x) { return x[0] * x[0] + x[1] * x[1]; }

const NP = 20, GENERATIONS = 60, pM = 0.2;
let pop = Array.from({length: NP}, () => [(Math.random() - 0.5) * 10, (Math.random() - 0.5) * 10]);

function fitness(p) { return 1 / (1 + f(p)); }

for (let g = 0; g < GENERATIONS; g++) {
  const scored = pop.map(p => ({ p, fit: fitness(p) }));
  scored.sort((a, b) => b.fit - a.fit);
  const elite = [scored[0].p];                    // Elitism
  const offspring = [];
  while (offspring.length < NP - 1) {
    const a = scored[Math.floor(Math.random() * NP)].p;
    const b = scored[Math.floor(Math.random() * NP)].p;
    const child = [Math.random() < 0.5 ? a[0] : b[0], Math.random() < 0.5 ? a[1] : b[1]];
    if (Math.random() < pM) child[Math.floor(Math.random() * 2)] += (Math.random() - 0.5);
    offspring.push(child);
  }
  pop = elite.concat(offspring);
  if (g % 10 === 0) {
    const best = Math.min(...pop.map(f));
    console.log("Generation " + g + ": best cost = " + best.toFixed(4));
  }
}
console.log("Final result — best cost: " + Math.min(...pop.map(f)).toFixed(6));
:::

:::note{title="Experiments"}
Disable elitism (empty `elite`) and observe the convergence: without elitism, the best individual found so far can be lost — the algorithm then behaves more like a random walk.
:::