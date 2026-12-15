Auf der vorigen Seite haben wir den *steepest descent hill climbing* algorithmus kennengelernt. Hier können Sie ihn direkt im Browser ausprobieren: Das Beispiel minimiert die einfache Funktion `f(x) = x²` in JavaScript.

Bearbeiten Sie den Code — etwa die Schrittweite ε oder die Startposition — und führen Sie ihn aus. Beobachten Sie, was passiert, wenn ε sehr klein oder sehr groß gewählt wird.

:::runnable{lang="js"}
// Hill Climbing (Steepest Descent) auf f(x) = x^2
function f(x) { return x * x; }

let x = 4.0;                 // Startposition
const epsilon = 0.5;         // Schrittweite (Heuristik)

for (let i = 0; i < 50; i++) {
  const links = x - epsilon;
  const rechts = x + epsilon;
  if (f(links) < f(x) && f(links) <= f(rechts)) {
    x = links;
  } else if (f(rechts) < f(x)) {
    x = rechts;
  } else {
    console.log("Schritt " + i + ": lokales Minimum bei x = " + x.toFixed(6) + ", f(x) = " + f(x).toFixed(6));
    break;
  }
  if (i % 10 === 0) console.log("Schritt " + i + ": x = " + x.toFixed(6) + ", f(x) = " + f(x).toFixed(6));
}
console.log("Ergebnis: x = " + x.toFixed(6) + " mit f(x) = " + f(x).toFixed(6));
:::

:::note{title="Beobachtung"}
Mit ε = 0.5 braucht das Verfahren nur wenige Schritte. Reduzieren Sie ε auf 0.01: Das Ergebnis wird genauer, aber die Anzahl der Iterationen steigt deutlich — genau der Trade-off aus der Theorie.
:::
