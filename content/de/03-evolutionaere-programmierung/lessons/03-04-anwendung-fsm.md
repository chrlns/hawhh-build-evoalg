Testen Sie Ihr Verständnis: Führen Sie den auf der letzten Seite beschriebenen endlichen Automaten interaktiv aus. Geben Sie eine Eingabesequenz aus `0` und `1` ein und sehen Sie, in welchem Zustand der Automat endet — und ob die Eingabe akzeptiert wird.

Der Automat: q₁ (Start) —`1`→ q₂ —`0`→ q₃ (Endzustand); in q₁ bei `0` Selbstschleife, in q₂ bei `1` Selbstschleife, in q₃ bei `0` oder `1` zurück nach q₂.

:::runnable{lang="js"}
// Endlicher Automat: delta[zustand][symbol]
const delta = {
  q1: { "0": "q1", "1": "q2" },
  q2: { "0": "q3", "1": "q2" },
  q3: { "0": "q2", "1": "q2" }
};
const endzustaende = ["q3"];

function pruefe(eingabe) {
  let z = "q1";
  for (const symbol of eingabe) {
    if (!delta[z][symbol]) { console.log("Ungültiges Symbol: " + symbol); return; }
    z = delta[z][symbol];
    console.log("  ...nach '" + symbol + "' bin ich in " + z);
  }
  const akzeptiert = endzustaende.includes(z);
  console.log("Eingabe '" + eingabe + "' endet in " + z + " → " + (akzeptiert ? "AKZEPTIERT" : "abgelehnt"));
}

pruefe("10");     // endet in q3 (Endzustand)
pruefe("101");    // endet in q2
pruefe("1101");   // eigener Test — was beobachten Sie?
:::

:::note{title="Bezug zur evolutionären Programmierung"}
In der evolutionären Programmierung wird genau ein solcher Automat (DEA) oft als **Genom** kodiert: Mutation und Rekombination verändern Übergangsfunktionen, und die Fitness bewertet, ob der Automat eine gewünschte Eingabe-Menge akzeptiert.
:::
