### 1. Topología mínima (complejificación)

NEAT inicializa la población primero con la complejidad más pequeña posible: las ARN tienen al inicio solo una capa de entrada y una capa de salida, cuyo número de neuronas viene dado por el caso de aplicación. El algoritmo **añade en su paso de mutación nuevas neuronas y conexiones**, de modo que con cada generación surgen individuos más complejos y diferentes. A este principio se lo llama **complejificación** (en inglés, *complexification*).

### 2. Seguimiento de cambios de topología (Innovation Numbers)

Si se hacen evolucionar topologías diferentes — es decir, un número diferente de conexiones y neuronas —, surge la pregunta de cómo pueden combinarse secciones de genes que pertenecen juntas en un vector unidimensional. NEAT resuelve el problema con una **Innovation Number** global, que se asigna a cada gen recién añadido. El número también se **hereda**, de modo que en los descendientes se puedan encontrar genes coincidentes para la fusión (cruce). El número de genes coincidentes determina además la semejanza entre individuos.

### 3. Especies

Cuando las ARN mutan en NEAT y aumenta su complejidad, es probable que la aptitud **disminuya primero**, antes de que los pesos estén entrenados para la nueva topología. Para que los individuos mutados no sean desplazados por competidores más simples debido a su debilidad inicial, NEAT introduce el concepto de **especie**:

- Si los individuos se parecen mucho (genoma muy similar), se agrupan en una especie.
- La herencia y la selección tienen lugar solo **dentro de una especie**.
- Así se asegura que los individuos topológicamente diferentes no se desplacen entre sí, sino solo a los ejemplares más débiles de su propia especie.

Con este concepto en NEAT es posible la **coevolución**: la optimización paralela de diferentes enfoques de solución a lo largo de muchas generaciones.