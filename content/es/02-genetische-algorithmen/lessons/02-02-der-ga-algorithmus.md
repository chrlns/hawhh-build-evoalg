El algoritmo genético básico se puede escribir como pseudocódigo (según Simon, *Evolutionary Optimization Algorithms*):

```text
Requiere: tasa de mutación p_m
Population := {NP individuos aleatorios x_i}
MIENTRAS no se cumpla el criterio de parada
    Determina la aptitud f(x_i) de cada individuo de la Population
    Kinder := {}
    MIENTRAS |Kinder| < |Population|
        Elige pareja (x_j, x_k) de la Population para la reproducción
        Genera hijos v1, v2 a partir de x_j, x_k
        Kinder := Kinder ∪ {(v1, v2)}
    FIN MIENTRAS
    Muta aleatoriamente Kinder con probabilidad p_m
    Population := Kinder
FIN MIENTRAS
```

:::figure{src="ga-ablauf.svg" alt="Funcionamiento del algoritmo genético: inicializar la población, evaluar la aptitud, seleccionar, recombinar, mutar — hasta que se cumpla el criterio de parada"}
:::

El algoritmo mostrado es inespecífico respecto a muchas de las operaciones utilizadas — a continuación entraremos en detalle en las decisiones individuales.
