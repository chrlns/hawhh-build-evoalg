## Optimizador global, pero no a ciegas

Los AE son **optimizadores globales** y no necesitan un modelo del problema. Aun así, puede ser ventajoso tener en cuenta **información específica del problema**, por ejemplo:

- el tamaño del espacio de búsqueda,
- restricciones (compare [Restricciones](05-01-randbedingungen.html)).

## Estrategias de búsqueda local

Las estrategias de búsqueda local pueden mejorar el resultado:

- El **AE busca de forma gruesa** (búsqueda global).
- Un **algoritmo (local) específico del problema hace el ajuste fino**.

¡Aproveche el conocimiento que usted tiene sobre el problema!