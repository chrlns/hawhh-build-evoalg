Para cada generación se realiza un paso de mutación para cada individuo. A partir de varios individuos de la generación actual se genera un vector mutado `v`. Storn y Price indican en su artículo original sobre DE el siguiente paso de mutación:

```text
v_{i,G+1} = x_{r1,G} + F · (x_{r2,G} − x_{r3,G})
```

donde `v` es el individuo mutado y `r1, r2, r3 ∈ {1, 2, …, NP}` se eligen al azar con `r1 ≠ r2 ≠ r3 ≠ i`.

`F ∈ (0, 2]` es un **factor de ponderación** (o tamaño de paso) que determina con qué proporción entra la diferencia de los dos vectores `r2` y `r3` en el vector mutado — de ahí también el nombre *Differential* Evolution.

En el paso de herencia, el vector mutado `v` se utiliza junto con el individuo actual `x` para generar un **vector de prueba** (en inglés, *trial vector*) `u`. Básicamente, se decide al azar qué parámetros de un individuo se conservan en la siguiente generación:

- Para cada parámetro `j` se elige un número aleatorio `r ∈ [0,1]`.
- Si `r ≤ CR`, el parámetro se elige de la **mutante**, y de lo contrario del **individuo original**.
- `CR ∈ [0, 1]` es la *tasa de cruce*, uno de los hiperparámetros del algoritmo.
- Además, se asegura que al menos un parámetro provenga de la mutante (un índice `j` elegido al azar siempre se toma de `v`).

El paso de selección decide qué individuo se transmite a la siguiente generación evaluándolo con la función de coste:

```text
c_x := f(x_{i,G})        (coste del individuo actual)
c_u := f(u_{i,G+1})      (coste del vector de prueba)
```

Si `c_u < c_x`, el nuevo individuo `u` se transmite a la siguiente generación; de lo contrario, se mantiene `x`. Así se asegura que **DE converge a una solución** (a diferencia del AG clásico sin elitismo).