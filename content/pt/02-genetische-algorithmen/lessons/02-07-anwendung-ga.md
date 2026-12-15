Implemente interativamente o algoritmo básico de [O algoritmo GA](02-02-der-ga-algorithmus.html): este mini-algoritmo genético minimiza a função Sphere `f(x) = x₁² + x₂²` sobre um vetor de valores reais.

O código é compactado de propósito: inicialização aleatória, seleção proporcional à fitness, crossover elemento por elemento, mutação com taxa `pM` e **elitismo** (o melhor indivíduo sobrevive inalterado).

:::runnable{lang="js"}
// Mini-GA em f(x) = x1^2 + x2^2  (elitismo ativo)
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
    console.log("Geração " + g + ": melhor custo = " + best.toFixed(4));
  }
}
console.log("Resultado final — melhor custo: " + Math.min(...pop.map(f)).toFixed(6));
:::

:::note{title="Experimentos"}
Desative o elitismo (esvazie `elite`) e observe a convergência: sem elitismo, o melhor indivíduo já encontrado pode se perder — o algoritmo passa então a se comportar mais como um Random Walk.
:::