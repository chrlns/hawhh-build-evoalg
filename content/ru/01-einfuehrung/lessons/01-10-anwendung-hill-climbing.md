На предыдущей странице мы познакомились с алгоритмом *steepest descent hill climbing*. Здесь вы можете опробовать его прямо в браузере: пример минимизирует простую функцию `f(x) = x²` на JavaScript.

Измените код — например шаг ε или стартовую позицию — и запустите его. Понаблюдайте, что происходит, если ε выбрана очень малой или очень большой.

:::runnable{lang="js"}
// Hill Climbing (Steepest Descent) для f(x) = x^2
function f(x) { return x * x; }

let x = 4.0;                 // стартовая позиция
const epsilon = 0.5;         // шаг (эвристика)

for (let i = 0; i < 50; i++) {
  const links = x - epsilon;
  const rechts = x + epsilon;
  if (f(links) < f(x) && f(links) <= f(rechts)) {
    x = links;
  } else if (f(rechts) < f(x)) {
    x = rechts;
  } else {
    console.log("Шаг " + i + ": локальный минимум при x = " + x.toFixed(6) + ", f(x) = " + f(x).toFixed(6));
    break;
  }
  if (i % 10 === 0) console.log("Шаг " + i + ": x = " + x.toFixed(6) + ", f(x) = " + f(x).toFixed(6));
}
console.log("Результат: x = " + x.toFixed(6) + " при f(x) = " + f(x).toFixed(6));
:::

:::note{title="Наблюдение"}
При ε = 0.5 методу требуется всего несколько шагов. Уменьшите ε до 0.01: результат станет точнее, но число итераций заметно вырастет — именно тот компромисс, о котором шла речь в теории.
:::