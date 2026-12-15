## ¡Una ejecución no basta!

Si se comparan dos algoritmos sobre la base de ejecuciones individuales (por ejemplo, los costes del mejor individuo por generación), la afirmación **no es correcta** — debido a la naturaleza estocástica de los AE, cada ejecución es diferente.

**Simulación Monte Carlo**: el experimento se repite *n* veces con **nuevos números aleatorios**. Solo entonces se pueden comparar algoritmos de forma sensata.

## Métricas de comparación

De las *n* repeticiones se pueden determinar, entre otras:

- **Media aritmética**
- **Varianza**
- **Best Case**
- **Worst Case**

## Tasa de éxito (Success Rate)

La tasa de éxito mide el porcentaje de simulaciones exitosas en las que se encuentra un valor por debajo de un **valor umbral**.

- La elección (arbitraria) del valor umbral y del número de ejecuciones **influye** en la tasa de éxito.
- Se requiere un número irrealmente grande de ejecuciones para obtener una estimación fiable.
- La tasa de éxito por sí sola **no es suficientemente concluyente** y debería complementarse con otras métricas.

## Números aleatorios

- La comprensión de los generadores de números aleatorios es decisiva para resultados de simulación de AE válidos.
- El generador de números aleatorios influye en el rendimiento del AE. Pero: la calidad del generador **no se correlaciona necesariamente** con la calidad de la solución del AE — eso depende del problema y del algoritmo.
- La mayoría de los números aleatorios son **pseudoaleatorios** y se generan con algoritmos deterministas. (¿Son entonces los AE realmente algoritmos estocásticos?)