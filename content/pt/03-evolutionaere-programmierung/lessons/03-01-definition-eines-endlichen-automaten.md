Autômatos finitos são modelos matemáticos abstratos que desempenham um papel central especialmente na ciência da computação teórica. Eles são um conceito fundamental para a modelagem de processos, algoritmos e processamento de informações — e frequentemente formam, na programação evolutiva, a codificação dos indivíduos a evoluir.

Um autômato finito (em inglês, *finite state machine*, FSM) é uma estrutura formal representada por uma 5-upla:

```text
M = (Q, Σ, δ, q₀, F)
```

onde:

- `Q` é um conjunto finito de **estados**.
- `Σ` é um conjunto finito de **símbolos de entrada** (o alfabeto de entrada).
- `δ: Q × Σ → Q` é a **função de transição**, que descreve a transição de um estado para outro com base em um símbolo de entrada.
- `q₀` é o **estado inicial**, com `q₀ ∈ Q`.
- `F` é o conjunto dos **estados finais**, com `F ⊆ Q`.

Um FSM processa uma sequência de entrada símbolo por símbolo, atualizando seu estado de acordo com a função de transição. O autômato **aceita** a entrada se, após o processamento, terminar em um estado final.