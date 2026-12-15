Hasta ahora se suponía que la función de aptitud está definida de forma unívoca. **¡No tiene por qué ser así!** Las evaluaciones aproximadas aparecen o se hacen necesarias cuando:

- la función de aptitud **tiene ruido**,
- las soluciones son **dependientes del tiempo o inestables**,
- el **cálculo es demasiado costoso**.

## Función de aptitud con ruido

Ejemplo del banco de pruebas de motores: el consumo se determina mediante el peso del combustible antes/después de la prueba; el análisis de gases de escape (CO, CO₂) es más laborioso. Frecuente al procesar **valores de medida** — cada sensor tiene más o menos ruido (procesos aleatorios).

Pregunta fundamental: ¿es el individuo realmente tan bueno/malo, o solo por influencias aleatorias?

**Solución**: el individuo se evalúa **varias veces en diferentes momentos y se promedia el valor de aptitud**.

## Soluciones estables

A veces es preferible una solución subóptima pero **más estable** (ejemplo de enrutamiento de coches: la ruta algo más larga en lugar del tramo más corto pero propenso a atascos). En el algoritmo se puede probar la estabilidad de las soluciones mediante ruido artificial.

## Evaluaciones que requieren mucho tiempo

La función de aptitud es crítica para el rendimiento de un AE — especialmente si es extremadamente costosa o se basa en una aplicación real. ¿Qué hacer?

- Utilizar AE que necesiten **la menor cantidad posible de evaluaciones de aptitud** (p. ej. estrategias evolutivas).
- Utilizar una **caché** para individuos ya evaluados.
- Utilizar un **modelo** que aproxime la función de aptitud real (evaluación de aptitud basada en modelos: M(x) ≈ F(x), con actualización regular del modelo mediante evaluaciones reales).