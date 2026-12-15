Realizzi interattivamente l'algoritmo base di [L'algoritmo GA](02-02-der-ga-algorithmus.html): questo mini-algoritmo genetico minimizza la funzione sferica `f(x) = x₁² + x₂²` su un vettore di valori reali.

Il codice è volutamente compatto: inizializzazione casuale, selezione proporzionale alla fitness, ricombinazione elemento per elemento, mutazione con tasso `pM` ed **elitismo** (il miglior individuo sopravvive invariato).

:::runnable{lang="js"}
// Mini-GA su f(x) = x1^2 + x2^2  (elitismo attivo)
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
    console.log("Generazione " + g + ": miglior costo = " + best.toFixed(4));
  }
}
console.log("Risultato finale — miglior costo: " + Math.min(...pop.map(f)).toFixed(6));
:::

:::note{title="Esperimenti"}
Disattivi l'elitismo (svuoti `elite`) e osserva la convergenza: senza elitismo il migliore individuo già trovato può andare perso — l'algoritmo si comporta allora piuttosto come un Random Walk.
:::