## Los AE son algoritmos estocásticos

Los algoritmos evolutivos dependen de números aleatorios — **cada ejecución es diferente**.

- Incluso con una probabilidad de éxito pequeña (pero mayor que 0) algo así es posible: ¡10 fallos y éxito en el intento 11!
- ¡**Controle el azar!**

## Semilla fija durante la depuración

Durante la depuración del código debería fijar una **semilla fija** para el generador de números aleatorios (RNG).

- Con semilla fija, cada ejecución repite exactamente el mismo desarrollo.
- Así puede distinguir si los malos resultados provienen del algoritmo o de la mala suerte con los números aleatorios.

:::note{title="Atención"}
Los resultados obtenidos con una única ejecución (aleatoria) son casi sin valor — compare siempre varias ejecuciones (veja la [simulación Monte Carlo](06-10-monte-carlo-simulation.html)).
:::