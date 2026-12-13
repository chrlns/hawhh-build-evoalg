On the previous page we got to know the *steepest descent hill climbing* algorithm. Here you can run it directly in the browser: The example minimizes the simple function `f(x) = x²` in JavaScript.

Edit the code — for example the step size ε or the start position — and run it. Observe what happens when ε is chosen to be very small or very large.

:::runnable{lang="js"}
// Hill Climbing (Steepest Descent) on f(x) = x^2
function f(x) { return x * x; }

let x = 4.0;                 // Start position
const epsilon = 0.5;         // Step size (heuristic)

for (let i = 0; i < 50; i++) {
  const left = x - epsilon;
  const right = x + epsilon;
  if (f(left) < f(x) && f(left) <= f(right)) {
    x = left;
  } else if (f(right) < f(x)) {
    x = right;
  } else {
    console.log("Step " + i + ": local minimum at x = " + x.toFixed(6) + ", f(x) = " + f(x).toFixed(6));
    break;
  }
  if (i % 10 === 0) console.log("Step " + i + ": x = " + x.toFixed(6) + ", f(x) = " + f(x).toFixed(6));
}
console.log("Result: x = " + x.toFixed(6) + " with f(x) = " + f(x).toFixed(6));
:::

:::note{title="Observation"}
With ε = 0.5 the procedure needs only a few steps. Reduce ε to 0.01: the result becomes more precise, but the number of iterations increases significantly — exactly the trade-off from the theory.
:::