Implemente de forma interactiva el algoritmo básico de [El algoritmo AG](02-02-der-ga-algorithmus.html): este mini algoritmo genético minimiza la función esfera `f(x) = x₁² + x₂²` sobre un vector de valores reales.

El código es deliberadamente compacto: inicialización aleatoria, selección proporcional a la aptitud, recombinación elemento a elemento, mutación con tasa `pM` y **elitismo** (el mejor individuo sobrevive sin cambios).

:::runnable{lang="js"}
// Mini-AG sobre f(x) = x1^2 + x2^2  (elitismo activo)
function f(x) { return x[0] * x[0] + x[1] * x[1]; }

const NP = 20, GENERATIONEN = 60, pM = 0.2;
let pop = Array.from({length: NP}, () => [(Math.random() - 0.5) * 10, (Math.random() - 0.5) * 10]);

function fitness(p) { return 1 / (1 + f(p)); }

for (let g = 0; g < GENERATIONEN; g++) {
  const bewertet = pop.map(p => ({ p, fit: fitness(p) }));
  bewertet.sort((a, b) => b.fit - a.fit);
  const elite = [bewertet[0].p];                    // Elitismo
  const kinder = [];
  while (kinder.length < NP - 1) {
    const a = bewertet[Math.floor(Math.random() * NP)].p;
    const b = bewertet[Math.floor(Math.random() * NP)].p;
    const kind = [Math.random() < 0.5 ? a[0] : b[0], Math.random() < 0.5 ? a[1] : b[1]];
    if (Math.random() < pM) kind[Math.floor(Math.random() * 2)] += (Math.random() - 0.5);
    kinder.push(kind);
  }
  pop = elite.concat(kinder);
  if (g % 10 === 0) {
    const best = Math.min(...pop.map(f));
    console.log("Generación " + g + ": mejor coste = " + best.toFixed(4));
  }
}
console.log("Resultado final — mejor coste: " + Math.min(...pop.map(f)).toFixed(6));
:::

:::note{title="Experimentos"}
Desactive el elitismo (deje `elite` vacío) y observe la convergencia: sin elitismo, el mejor individuo ya encontrado puede perderse — el algoritmo se comporta entonces más como un Random Walk.
:::