Nella pagina precedente abbiamo conosciuto l'algoritmo *steepest descent hill climbing*. Qui può provarlo direttamente nel browser: l'esempio minimizza la semplice funzione `f(x) = x²` in JavaScript.

Modifichi il codice — per esempio l'ampiezza del passo ε o la posizione iniziale — ed esegua. Osservi cosa succede quando si sceglie ε molto piccolo o molto grande.

:::runnable{lang="js"}
// Hill Climbing (Steepest Descent) su f(x) = x^2
function f(x) { return x * x; }

let x = 4.0;                 // Posizione iniziale
const epsilon = 0.5;         // Ampiezza del passo (euristica)

for (let i = 0; i < 50; i++) {
  const links = x - epsilon;
  const rechts = x + epsilon;
  if (f(links) < f(x) && f(links) <= f(rechts)) {
    x = links;
  } else if (f(rechts) < f(x)) {
    x = rechts;
  } else {
    console.log("Passo " + i + ": minimo locale in x = " + x.toFixed(6) + ", f(x) = " + f(x).toFixed(6));
    break;
  }
  if (i % 10 === 0) console.log("Passo " + i + ": x = " + x.toFixed(6) + ", f(x) = " + f(x).toFixed(6));
}
console.log("Risultato: x = " + x.toFixed(6) + " con f(x) = " + f(x).toFixed(6));
:::

:::note{title="Osservazione"}
Con ε = 0.5 il metodo necessita solo di pochi passi. Riduca ε a 0.01: il risultato diventa più preciso, ma il numero di iterazioni aumenta notevolmente — esattamente il compromesso dalla teoria.
:::