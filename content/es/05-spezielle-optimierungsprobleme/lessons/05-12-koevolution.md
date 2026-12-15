## Evaluación mediante casos de prueba

Para muchos problemas no se puede determinar en absoluto ninguna función de evaluación generalmente válida.

Ejemplo: para una ciudad se quieren ajustar los intervalos de los semáforos de modo que los tiempos de espera sean bajos en todas las situaciones de tráfico. Se dispone de datos de diversas situaciones de tráfico, sobre cuya base se simulan varios ciclos.

- Enfoque intuitivo: nos restringimos a **casos de prueba**.
- Problema: el AE optimiza sobre los casos de prueba → **¡sin generalización!**

## Algoritmo coevolutivo

- Población P^(L) de **candidatos a solución** y población P^(T) de **casos de prueba**.
- En cada prueba se evalúa un individuo en relación con un caso de prueba.
- Sea x ∈ [0, 1] la evaluación de un individuo respecto a una prueba — entonces **1 − x es la evaluación de la prueba**.
- Las últimas v evaluaciones se guardan en el individuo y en el caso de prueba → **formación del valor medio**.
- Selección basada en aptitud del individuo y de la prueba.

Así surgen presión mutua y adaptación en ambos lados — un patrón típico en procesos evolutivos prácticos.