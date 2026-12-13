Finite automata are abstract mathematical models that play a central role, particularly in theoretical computer science. They are a fundamental concept for modeling processes, algorithms, and information processing — and in evolutionary programming they often form the encoding of the individuals to be evolved.

A finite automaton (English: *finite state machine*, FSM) is a formal structure represented by a 5-tuple:

```text
M = (Q, Σ, δ, q₀, F)
```

where:

- `Q` is a finite set of **states**.
- `Σ` is a finite set of **input symbols** (the input alphabet).
- `δ: Q × Σ → Q` is the **transition function**, which describes the transition from one state to another based on an input symbol.
- `q₀` is the **start state**, with `q₀ ∈ Q`.
- `F` is the set of **final states**, with `F ⊆ Q`.

An FSM processes an input sequence symbol by symbol, updating its state according to the transition function. The automaton **accepts** the input if it lands in a final state after the processing.