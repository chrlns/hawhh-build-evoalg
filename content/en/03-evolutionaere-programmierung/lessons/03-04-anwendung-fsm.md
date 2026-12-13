Test your understanding: interactively execute the finite automaton described on the previous page. Enter an input sequence of `0` and `1` and see in which state the automaton ends — and whether the input is accepted.

The automaton: q₁ (start) —`1`→ q₂ —`0`→ q₃ (final state); in q₁ on `0` self-loop, in q₂ on `1` self-loop, in q₃ on `0` or `1` back to q₂.

:::runnable{lang="js"}
// Finite automaton: delta[state][symbol]
const delta = {
  q1: { "0": "q1", "1": "q2" },
  q2: { "0": "q3", "1": "q2" },
  q3: { "0": "q2", "1": "q2" }
};
const finalStates = ["q3"];

function check(input) {
  let z = "q1";
  for (const symbol of input) {
    if (!delta[z][symbol]) { console.log("Invalid symbol: " + symbol); return; }
    z = delta[z][symbol];
    console.log("  ...after '" + symbol + "' I am in " + z);
  }
  const accepted = finalStates.includes(z);
  console.log("Input '" + input + "' ends in " + z + " → " + (accepted ? "ACCEPTED" : "rejected"));
}

check("10");     // ends in q3 (final state)
check("101");    // ends in q2
check("1101");   // your own test — what do you observe?
:::

:::note{title="Connection to evolutionary programming"}
In evolutionary programming, exactly such an automaton (DFA) is often encoded as a **genome**: mutation and recombination alter transition functions, and the fitness evaluates whether the automaton accepts a desired set of inputs.
:::