¿Qué tan buena es una aproximación al frente de Pareto? Un criterio para ello es el **hipervolumen**.

Dados m puntos de la frente de Pareto aproximada P_f con valores de función de k dimensiones f(x_j). Entonces se cumple:

```text
S(P_f) = Σ (j=1..m)  Π (i=1..k)  f_i(x_j)
```

En un problema de minimización: **cuanto más pequeño el hipervolumen, mejor** la aproximación al frente de Pareto.

Ejemplo: P_f = {[1, 5], [2, 3], [5, 1]} → 1·5 + 2·3 + 5·1 = 5 + 6 + 5 = **16**.

## Mejoras

- Problema: ¿qué pasa con m = 0? ¿Más puntos = peor?
- Mejora 1: **normalizar el hipervolumen con el número de puntos**.
- Mejora 2: determinar el hipervolumen respecto a otro **punto de referencia r** — en problemas de minimización entonces se **maximiza** el hipervolumen.