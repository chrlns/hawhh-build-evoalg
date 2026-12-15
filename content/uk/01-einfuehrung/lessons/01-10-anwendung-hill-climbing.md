На попередній сторінці ми ознайомилися з алгоритмом *steepest descent hill climbing*. Тут ви можете випробувати його безпосередньо у браузері: приклад мінімізує просту функцію `f(x) = x²` у JavaScript.

Змініть код — напр. крок ε або початкову позицію — і запустіть його. Спостерігайте, що відбувається, коли ε дуже мале або дуже велике.

:::runnable{lang="js"}
// Hill Climbing (Steepest Descent) для f(x) = x^2
function f(x) { return x * x; }

let x = 4.0;                 // Початкова позиція
const epsilon = 0.5;         // Крок (евристика)

for (let i = 0; i < 50; i++) {
  const links = x - epsilon;
  const rechts = x + epsilon;
  if (f(links) < f(x) && f(links) <= f(rechts)) {
    x = links;
  } else if (f(rechts) < f(x)) {
    x = rechts;
  } else {
    console.log("Крок " + i + ": локальний мінімум при x = " + x.toFixed(6) + ", f(x) = " + f(x).toFixed(6));
    break;
  }
  if (i % 10 === 0) console.log("Крок " + i + ": x = " + x.toFixed(6) + ", f(x) = " + f(x).toFixed(6));
}
console.log("Результат: x = " + x.toFixed(6) + " з f(x) = " + f(x).toFixed(6));
:::

:::note{title="Спостереження"}
При ε = 0.5 методу потрібно мало кроків. Зменшіть ε до 0.01: результат стане точнішим, але кількість ітерацій значно зросте — саме той компроміс із теорії.
:::