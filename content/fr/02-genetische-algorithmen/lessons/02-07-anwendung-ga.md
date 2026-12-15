Mettez en œuvre de manière interactive l’algorithme de base de [L’algorithme GA](02-02-der-ga-algorithmus.html) : ce mini-algorithme génétique minimise la fonction sphère `f(x) = x₁² + x₂²` sur un vecteur de valeurs réelles.

Le code est volontairement compact : initialisation aléatoire, sélection proportionnelle à la fitness, rekombination élément par élément, mutation avec le taux `pM` et **élitisme** (le meilleur individu survit inchangé).

:::runnable{lang="js"}
// Mini-GA sur f(x) = x1^2 + x2^2  (élitisme actif)
function f(x) { return x[0] * x[0] + x[1] * x[1]; }

const NP = 20, GENERATIONS = 60, pM = 0.2;
let pop = Array.from({length: NP}, () => [(Math.random() - 0.5) * 10, (Math.random() - 0.5) * 10]);

function fitness(p) { return 1 / (1 + f(p)); }

for (let g = 0; g < GENERATIONS; g++) {
  const scored = pop.map(p => ({ p, fit: fitness(p) }));
  scored.sort((a, b) => b.fit - a.fit);
  const elite = [scored[0].p];                    // Élitisme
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
    console.log("Génération " + g + " : meilleur coût = " + best.toFixed(4));
  }
}
console.log("Résultat final — meilleur coût : " + Math.min(...pop.map(f)).toFixed(6));
:::

:::note{title="Expérimentations"}
Désactivez l’élitisme (videz `elite`) et observez la convergence : sans élitisme, le meilleur individu déjà trouvé peut être perdu — l’algorithme se comporte alors plutôt comme une marche aléatoire.
:::