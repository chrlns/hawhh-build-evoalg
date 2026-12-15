Teste sua compreensão: execute interativamente o autômato finito descrito na página anterior. Digite uma sequência de entrada de `0` e `1` e veja em qual estado o autômato termina — e se a entrada é aceita.

O autômato: q₁ (inicial) —`1`→ q₂ —`0`→ q₃ (estado final); em q₁ com `0` laço, em q₂ com `1` laço, em q₃ com `0` ou `1` de volta para q₂.

:::runnable{lang="js"}
// Autômato finito: delta[estado][símbolo]
const delta = {
  q1: { "0": "q1", "1": "q2" },
  q2: { "0": "q3", "1": "q2" },
  q3: { "0": "q2", "1": "q2" }
};
const endzustaende = ["q3"];

function pruefe(eingabe) {
  let z = "q1";
  for (const symbol of eingabe) {
    if (!delta[z][symbol]) { console.log("Símbolo inválido: " + symbol); return; }
    z = delta[z][symbol];
    console.log("  ...após '" + symbol + "' estou em " + z);
  }
  const akzeptiert = endzustaende.includes(z);
  console.log("Entrada '" + eingabe + "' termina em " + z + " → " + (akzeptiert ? "ACEITA" : "rejeitada"));
}

pruefe("10");     // termina em q3 (estado final)
pruefe("101");    // termina em q2
pruefe("1101");   // teste próprio — o que você observa?
:::

:::note{title="Relação com a programação evolutiva"}
Na programação evolutiva, exatamente tal autômato (AFD) é frequentemente codificado como **genoma**: mutação e crossover alteram funções de transição, e a fitness avalia se o autômato aceita um determinado conjunto de entradas.
:::