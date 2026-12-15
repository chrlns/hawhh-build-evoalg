## Enfoque de decodificador

En el enfoque de decodificador se optimiza sobre un **nuevo genotipo**; la decodificación del genotipo genera exclusivamente soluciones válidas en el espacio de búsqueda original.

:::note{title="Requisito: conocimiento"}
La propiedad *conocimiento* es imprescindible — las restricciones deben estar disponibles como fórmula matemática.
:::

Ejemplo para Ω = [0, 6] × [0, 4] con la decodificación:

```text
dec(x, y) = (x, y)                                   si y < 1
dec(x, y) = (4/3 · (y − 1) + (7 − y)/6 · x,  y)      si y ≥ 1
```

## Funciones de penalización

Idea: **penalización de individuos inválidos** en la función de aptitud.

Si la función de aptitud no es ejecutable para individuos inválidos, entonces:

```text
f̃(x) = f(x)            si x es válido
f̃(x) = f'(x)           si x es inválido
```

En caso contrario (aptitud calculable):

```text
f̃(x) = f(x)            si x es válido
f̃(x) = f(x) + Penal(x) si x es inválido
```

Lo importante es que un individuo inválido, a pesar de la penalización, sea evaluado peor que cualquier individuo válido: para todos los x inválidos y todos los y válidos se cumple `f̃(x) < max f̃(y)` o, en otras palabras, `f̃(y) es superior a todo x inválido`.