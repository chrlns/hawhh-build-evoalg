Setzen Sie den Grundalgorithmus aus [Der GA-Algorithmus](02-02-der-ga-algorithmus.html) interaktiv um: Dieser Mini-Genetische Algorithmus minimiert die Sphere-Funktion `f(x) = x₁² + x₂²` auf einem Vektor aus reellen Werten.

Der Code ist bewusst kompakt: zufällige Initialisierung, fitnessproportionale Selektion, elemente-weise Rekombination, Mutation mit Rate `pM` und **Elitismus** (das beste Individuum überlebt unverändert).

:::runnable{lang="js"}
// Mini-GA auf f(x) = x1^2 + x2^2  (Elitismus aktiv)
function f(x) { return x[0] * x[0] + x[1] * x[1]; }

const NP = 20, GENERATIONEN = 60, pM = 0.2;
let pop = Array.from({length: NP}, () => [(Math.random() - 0.5) * 10, (Math.random() - 0.5) * 10]);

function fitness(p) { return 1 / (1 + f(p)); }

for (let g = 0; g < GENERATIONEN; g++) {
  const bewertet = pop.map(p => ({ p, fit: fitness(p) }));
  bewertet.sort((a, b) => b.fit - a.fit);
  const elite = [bewertet[0].p];                    // Elitismus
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
    console.log("Generation " + g + ": beste Kosten = " + best.toFixed(4));
  }
}
console.log("Endergebnis — beste Kosten: " + Math.min(...pop.map(f)).toFixed(6));
:::

:::note{title="Experimente"}
Deaktivieren Sie den Elitismus (leeren Sie `elite`) und beobachten Sie die Konvergenz: Ohne Elitismus kann das bereits gefundene beste Individuum verloren gehen — der Algorithmus verhält sich dann eher wie ein Random Walk.
:::
