:::note{title="¿Unimodal? — La práctica es multimodal"}
Las funciones muy simples con solo un extremo (unimodales) son raras en la práctica. Por lo general queremos estudiar funciones **multimodales**, que poseen varios puntos extremos. Aquí Hill Climbing llega a sus límites: por principio, debido a la estrategia de búsqueda local, elige el mínimo más cercano.
:::

Figura: la función de Fletcher-Powell es un ejemplo de función de prueba multimodal con muchos mínimos locales.

![Función de Fletcher-Powell, representación tridimensional con muchos mínimos locales](../assets/media/fletcher_powell.png)

Volvamos a la imagen del montañista: supongamos que el montañista no va solo, sino en un grupo más grande. Idealmente, todos saltan en paracaídas distribuidos de forma uniforme sobre toda la cordillera. Si luego cada uno aplica por su cuenta el algoritmo del montañista, aterrizarán (siempre que haya varias montañas) en cumbres diferentes. Al final solo comparan los valores de sus altímetros.

Trasladado a los algoritmos: no partimos de un único punto de partida (aleatorio), sino de varios puntos iniciales, distribuidos en la medida de lo posible de forma uniforme por todo el espacio de búsqueda. A estos puntos del espacio de búsqueda se les llama, por analogía con la biología, **individuos** (o, en términos más matemáticos: *candidatos a solución*), y a su conjunto, **población**. Los AE combinan el principio básico de la adaptación iterativa de la solución con la idea de la población — sobre esto, más adelante en los [principios básicos](01-12-iterative-anpassung-und-population.html).