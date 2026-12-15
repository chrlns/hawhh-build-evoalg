Sur la page précédente, nous avons découvert l’algorithme *steepest descent hill climbing*. Vous pouvez l’exécuter directement dans le navigateur : l’exemple minimise la fonction simple `f(x) = x²` en JavaScript.

Modifiez le code — par exemple la taille de pas ε ou la position de départ — et exécutez-le. Observez ce qui se passe lorsque ε est choisi très petit ou très grand.

:::runnable{lang="js"}
// Hill Climbing (Steepest Descent) sur f(x) = x^2
function f(x) { return x * x; }

let x = 4.0;                 // Position de départ
const epsilon = 0.5;         // Taille de pas (heuristique)

for (let i = 0; i < 50; i++) {
  const left = x - epsilon;
  const right = x + epsilon;
  if (f(left) < f(x) && f(left) <= f(right)) {
    x = left;
  } else if (f(right) < f(x)) {
    x = right;
  } else {
    console.log("Pas " + i + " : minimum local en x = " + x.toFixed(6) + ", f(x) = " + f(x).toFixed(6));
    break;
  }
  if (i % 10 === 0) console.log("Pas " + i + " : x = " + x.toFixed(6) + ", f(x) = " + f(x).toFixed(6));
}
console.log("Résultat : x = " + x.toFixed(6) + " avec f(x) = " + f(x).toFixed(6));
:::

:::note{title="Observation"}
Avec ε = 0.5, la procédure ne nécessite que peu de pas. Réduisez ε à 0.01 : le résultat devient plus précis, mais le nombre d’itérations augmente nettement — c’est exactement le compromis issu de la théorie.
:::