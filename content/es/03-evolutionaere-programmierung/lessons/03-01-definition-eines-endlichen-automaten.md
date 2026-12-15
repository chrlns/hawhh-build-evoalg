Los autómatas finitos son modelos matemáticos abstractos que desempeñan un papel central especialmente en la informática teórica. Son un concepto fundamental para el modelado de procesos, algoritmos y procesamiento de la información, y en la programación evolutiva forman a menudo la codificación de los individuos a evolucionar.

Un autómata finito (en inglés, *finite state machine*, FSM) es una estructura formal representada mediante una 5-tupla:

```text
M = (Q, Σ, δ, q₀, F)
```

donde:

- `Q` es un conjunto finito de **estados**.
- `Σ` es un conjunto finito de **símbolos de entrada** (el alfabeto de entrada).
- `δ: Q × Σ → Q` es la **función de transición**, que describe el paso de un estado a otro basándose en un símbolo de entrada.
- `q₀` es el **estado inicial**, con `q₀ ∈ Q`.
- `F` es el conjunto de **estados finales**, con `F ⊆ Q`.

Un FSM procesa una secuencia de entrada símbolo por símbolo actualizando su estado según la función de transición. El autómata **acepta** la entrada si tras el procesamiento termina en un estado final.