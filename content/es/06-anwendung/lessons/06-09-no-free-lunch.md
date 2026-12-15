## El teorema de no free lunch

> "All optimization algorithms perform equally well when averaged over all possible problems."
> — Wolpert y Macready, 1997

¿Entonces por qué seguir pensando en algoritmos de optimización?

- Para **problemas específicos**, el algoritmo A puede ser mejor que el algoritmo B.
- Afirmaciones generales como "el algoritmo C es el mejor AE" son difíciles.
- ¿Es DE, por ejemplo, mejor que adivinar al azar (Random Search)? El teorema NFL dice: en promedio, ¡**no**! DE **puede** sin embargo ser mejor para problemas específicos — quizás también para los que típicamente nos interesan.
- Por lo tanto, no existe ningún algoritmo que sea mejor que todos los demás para **todos** los problemas de optimización. Pero sí existe un algoritmo que es mejor para un **subconjunto definido** de problemas.
- Nuestra tarea: **encontrar AE que funcionen bien en un conjunto definido de problemas de optimización.**

## Delimitar correctamente las afirmaciones

Quien prueba algoritmos solo en un subconjunto de problemas solo puede hacer afirmaciones **sobre ese subconjunto**:

- No **así**: "Por lo tanto, vemos que A es mejor que B para la optimización de funciones."
- Más bien **así**: "Por lo tanto, vemos que A es mejor que B para la optimización de las funciones investigadas en este trabajo."