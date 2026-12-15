Ponga a prueba su comprensión: ejecute de forma interactiva el autómata finito descrito en la página anterior. Introduzca una secuencia de entrada de `0` y `1` y vea en qué estado termina el autómata — y si la entrada es aceptada.

El autómata: q₁ (inicial) —`1`→ q₂ —`0`→ q₃ (estado final); en q₁ con `0` bucle, en q₂ con `1` bucle, en q₃ con `0` o `1` de vuelta a q₂.

:::runnable{lang="js"}
// Autómata finito: delta[estado][símbolo]
const delta = {
  q1: { "0": "q1", "1": "q2" },
  q2: { "0": "q3", "1": "q2" },
  q3: { "0": "q2", "1": "q2" }
};
const endzustaende = ["q3"];

function pruefe(eingabe) {
  let z = "q1";
  for (const symbol of eingabe) {
    if (!delta[z][symbol]) { console.log("Símbolo no válido: " + symbol); return; }
    z = delta[z][symbol];
    console.log("  ...tras '" + symbol + "' estoy en " + z);
  }
  const akzeptiert = endzustaende.includes(z);
  console.log("La entrada '" + eingabe + "' termina en " + z + " → " + (akzeptiert ? "ACEPTADA" : "rechazada"));
}

pruefe("10");     // termina en q3 (estado final)
pruefe("101");    // termina en q2
pruefe("1101");   // prueba propia — ¿qué observa?
:::

:::note{title="Relación con la programación evolutiva"}
En la programación evolutiva, precisamente un autómata de este tipo (AFD) se codifica a menudo como **genoma**: la mutación y la recombinación modifican las funciones de transición, y la aptitud evalúa si el autómata acepta un conjunto de entrada deseado.
:::