Na página anterior, conhecemos o algoritmo *steepest descent hill climbing*. Aqui você pode executá-lo diretamente no navegador: o exemplo minimiza a função simples `f(x) = x²` em JavaScript.

Edite o código — por exemplo, o tamanho do passo ε ou a posição inicial — e execute-o. Observe o que acontece quando ε é escolhido muito pequeno ou muito grande.

:::runnable{lang="js"}
// Hill Climbing (Steepest Descent) em f(x) = x^2
function f(x) { return x * x; }

let x = 4.0;                 // posição inicial
const epsilon = 0.5;         // tamanho do passo (heurística)

for (let i = 0; i < 50; i++) {
  const links = x - epsilon;
  const rechts = x + epsilon;
  if (f(links) < f(x) && f(links) <= f(rechts)) {
    x = links;
  } else if (f(rechts) < f(x)) {
    x = rechts;
  } else {
    console.log("Passo " + i + ": mínimo local em x = " + x.toFixed(6) + ", f(x) = " + f(x).toFixed(6));
    break;
  }
  if (i % 10 === 0) console.log("Passo " + i + ": x = " + x.toFixed(6) + ", f(x) = " + f(x).toFixed(6));
}
console.log("Resultado: x = " + x.toFixed(6) + " com f(x) = " + f(x).toFixed(6));
:::

:::note{title="Observação"}
Com ε = 0.5, o método precisa de apenas poucos passos. Reduza ε para 0.01: o resultado fica mais preciso, mas o número de iterações aumenta bastante — exatamente o trade-off da teoria.
:::