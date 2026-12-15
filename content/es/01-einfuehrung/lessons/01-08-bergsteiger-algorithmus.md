:::figure{src="hillclimbing-lokale-optima.svg" alt="Paisaje de aptitud con varios óptimos locales y uno global: el ascenso por la pendiente queda atrapado en el óptimo local"}
:::

```text
MIENTRAS no se alcanza la cumbre
    ELIGE dirección con mayor pendiente
    ANDA un paso en la dirección elegida
FIN MIENTRAS
```

Este algoritmo llega a su fin, siempre que exista realmente una cumbre: en cada paso elegimos la dirección que nos acerca más a la cumbre. Sin embargo, en una superficie infinita sin elevaciones este enfoque no funcionaría.

Pero la descripción es imprecisa: ¿cómo sabemos cuándo hemos llegado a la cumbre? ¿Y cómo elegimos la dirección con la mayor pendiente? Girar en cada dirección posible y comprobar la pendiente sería laborioso y lento.

Una alternativa: en cuanto hayamos encontrado una dirección con cualquier pendiente positiva, seguimos caminando y solo elegimos una nueva dirección cuando en la dirección actual ya no se pueda seguir subiendo. En lugar de una búsqueda exhaustiva, basta con que la nueva dirección sea *aproximadamente* mejor — también la aceptamos si no es óptima. A esto se llama **heurística**. Podemos elegir una nueva dirección al azar (*aleatorización*) o derivarla de la dirección actual.

```text
MIENTRAS exista una dirección d con pendiente positiva
    ANDA n pasos en la dirección elegida
    ELIGE heurísticamente nueva dirección d_h con pendiente(d_h) > pendiente(d)
    d := d_h
FIN MIENTRAS
```
