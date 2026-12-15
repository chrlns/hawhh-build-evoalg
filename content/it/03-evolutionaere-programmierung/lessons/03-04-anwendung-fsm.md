Provini la sua comprensione: esegua interattivamente l'automa finito descritto nella pagina precedente. Inserisca una sequenza in ingresso di `0` e `1` e veda in quale stato l'automa termina — e se l'ingresso viene accettato.

L'automa: q₁ (iniziale) —`1`→ q₂ —`0`→ q₃ (stato finale); in q₁ con `0` autoanello, in q₂ con `1` autoanello, in q₃ con `0` oppure `1` ritorno a q₂.

:::runnable{lang="js"}
// Automa finito: delta[stato][simbolo]
const delta = {
  q1: { "0": "q1", "1": "q2" },
  q2: { "0": "q3", "1": "q2" },
  q3: { "0": "q2", "1": "q2" }
};
const endzustaende = ["q3"];

function pruefe(eingabe) {
  let z = "q1";
  for (const symbol of eingabe) {
    if (!delta[z][symbol]) { console.log("Simbolo non valido: " + symbol); return; }
    z = delta[z][symbol];
    console.log("  ...dopo '" + symbol + "' sono in " + z);
  }
  const akzeptiert = endzustaende.includes(z);
  console.log("Ingresso '" + eingabe + "' termina in " + z + " → " + (akzeptiert ? "ACCETTATO" : "rifiutato"));
}

pruefe("10");     // termina in q3 (stato finale)
pruefe("101");    // termina in q2
pruefe("1101");   // test personale — cosa osserva?
:::

:::note{title="Riferimento alla programmazione evolutiva"}
Nella programmazione evolutiva proprio un tale automa (AFD) viene spesso codificato come **genoma**: mutazione e ricombinazione modificano le funzioni di transizione, e la fitness valuta se l'automa accetta un insieme di ingressi desiderato.
:::