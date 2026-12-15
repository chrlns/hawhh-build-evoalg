Para representar visualmente un FSM se suele utilizar un **diagrama de estados**: cada estado se representa mediante un círculo y las transiciones mediante flechas. El estado inicial se marca con una flecha y un círculo vacío, los estados finales con círculos dobles.

Ejemplo: un autómata con los estados q₁ (inicial), q₂ y q₃ (estado final) sobre el alfabeto {0, 1}:

- En q₁: con la entrada `0` el autómata permanece en q₁ (bucle); con `1` pasa a q₂.
- En q₂: con `1` permanece en q₂; con `0` pasa a q₃.
- En q₃: con `0` o `1` vuelve a q₂.

La secuencia de entrada `101` recorre así desde q₁ por q₂ → q₃ → q₂ y **no** es aceptada por este autómata (q₂ no es un estado final), mientras que la secuencia `10` termina en q₃ y sí es aceptada.