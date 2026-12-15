Testez votre compréhension : exécutez de manière interactive l'automate fini décrit à la page précédente. Saisissez une séquence d'entrée composée de `0` et de `1` et voyez dans quel état l'automate se termine — et si l'entrée est acceptée.

L'automate : q₁ (initial) —`1`→ q₂ —`0`→ q₃ (état final) ; dans q₁ à `0` boucle sur lui-même, dans q₂ à `1` boucle sur lui-même, dans q₃ à `0` ou `1` retour en q₂.

:::runnable{lang="js"}
// Automate fini : delta[etat][symbole]
const delta = {
  q1: { "0": "q1", "1": "q2" },
  q2: { "0": "q3", "1": "q2" },
  q3: { "0": "q2", "1": "q2" }
};
const finalStates = ["q3"];

function check(input) {
  let z = "q1";
  for (const symbol of input) {
    if (!delta[z][symbol]) { console.log("Symbole invalide : " + symbol); return; }
    z = delta[z][symbol];
    console.log("  ...après « " + symbol + " », je suis en " + z);
  }
  const accepted = finalStates.includes(z);
  console.log("L'entrée « " + input + " » se termine en " + z + " → " + (accepted ? "ACCEPTÉE" : "refusée"));
}

check("10");     // se termine en q3 (état final)
check("101");    // se termine en q2
check("1101");   // votre propre test — que constatez-vous ?
:::

:::note{title="Lien avec la programmation évolutionnaire"}
En programmation évolutionnaire, un tel automate (AFD) est souvent codé comme **génome** : la mutation et la rekombination modifient les fonctions de transition, et la fitness évalue si l'automate accepte un ensemble d'entrées souhaité.
:::