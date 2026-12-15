Gli automi finiti sono modelli matematici astratti che svolgono un ruolo centrale soprattutto nell'informatica teorica. Essi sono un concetto fondamentale per la modellazione di processi, algoritmi e elaborazione dell'informazione — e nella programmazione evolutiva costituiscono spesso la codifica degli individui da evolvere.

Un automa finito (in inglese *finite state machine*, FSM) è una struttura formale rappresentata da una 5-tupla:

```text
M = (Q, Σ, δ, q₀, F)
```

dove:

- `Q` è un insieme finito di **stati**.
- `Σ` è un insieme finito di **simboli in ingresso** (l'alfabeto di ingresso).
- `δ: Q × Σ → Q` è la **funzione di transizione**, che descrive il passaggio da uno stato a un altro in base a un simbolo in ingresso.
- `q₀` è lo **stato iniziale**, con `q₀ ∈ Q`.
- `F` è l'insieme degli **stati finali**, con `F ⊆ Q`.

Un FSM elabora una sequenza in ingresso simbolo per simbolo, aggiornando il proprio stato secondo la funzione di transizione. L'automa **accetta** l'ingresso se, dopo l'elaborazione, termina in uno stato finale.