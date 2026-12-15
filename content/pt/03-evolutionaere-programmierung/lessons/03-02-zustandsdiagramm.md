Para representar um FSM visualmente, usa-se frequentemente um **diagrama de estados**: cada estado é representado por um círculo, as transições por setas. O estado inicial é marcado por uma seta com um círculo vazio, os estados finais por círculos duplos.

Exemplo: um autômato com os estados q₁ (inicial), q₂ e q₃ (estado final) sobre o alfabeto {0, 1}:

- Em q₁: com a entrada `0`, o autômato permanece em q₁ (laço); com `1`, ele vai para q₂.
- Em q₂: com `1`, ele permanece em q₂; com `0`, ele vai para q₃.
- Em q₃: com `0` ou `1`, ele volta para q₂.

A sequência de entrada `101` percorre, nesse caso, de q₁ via q₂ → q₃ → q₂ e **não** é aceita por este autômato (q₂ não é um estado final); a sequência `10`, por outro lado, termina em q₃ e é aceita.