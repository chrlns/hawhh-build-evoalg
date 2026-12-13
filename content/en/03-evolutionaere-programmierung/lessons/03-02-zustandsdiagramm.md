To represent an FSM visually, one often uses a **state diagram**: each state is represented by a circle, transitions by arrows. The start state is marked by an arrow with an empty circle, final states by double circles.

Example: an automaton with the states q₁ (start), q₂, and q₃ (final state) over the alphabet {0, 1}:

- In q₁: on input `0` the automaton stays in q₁ (self-loop); on `1` it goes to q₂.
- In q₂: on `1` it stays in q₂; on `0` it goes to q₃.
- In q₃: on `0` or `1` it goes back to q₂.

The input sequence `101` thus leads from q₁ via q₂ → q₃ → q₂ and is **not** accepted by this automaton (q₂ is not a final state), whereas the sequence `10` ends in q₃ and is accepted.