En la página anterior conocimos el algoritmo *steepest descent hill climbing*. Aquí puede probarlo directamente en el navegador: el ejemplo minimiza la función sencilla `f(x) = x²` en JavaScript.

Modifique el código — por ejemplo, el tamaño de paso ε o la posición inicial — y ejecútelo. Observe lo que ocurre si ε se elige muy pequeño o muy grande.

:::runnable{lang="js"}
// Hill Climbing (Steepest Descent) sobre f(x) = x^2
function f(x) { return x * x; }

let x = 4.0;                 // Posición inicial
const epsilon = 0.5;         // Tamaño de paso (heurística)

for (let i = 0; i < 50; i++) {
  const links = x - epsilon;
  const rechts = x + epsilon;
  if (f(links) < f(x) && f(links) <= f(rechts)) {
    x = links;
  } else if (f(rechts) < f(x)) {
    x = rechts;
  } else {
    console.log("Paso " + i + ": mínimo local en x = " + x.toFixed(6) + ", f(x) = " + f(x).toFixed(6));
    break;
  }
  if (i % 10 === 0) console.log("Paso " + i + ": x = " + x.toFixed(6) + ", f(x) = " + f(x).toFixed(6));
}
console.log("Resultado: x = " + x.toFixed(6) + " con f(x) = " + f(x).toFixed(6));
:::

:::note{title="Observación"}
Con ε = 0.5 el procedimiento necesita solo unos pocos pasos. Reduzca ε a 0.01: el resultado será más preciso, pero el número de iteraciones aumenta notablemente — exactamente el compromiso (trade-off) de la teoría.
:::