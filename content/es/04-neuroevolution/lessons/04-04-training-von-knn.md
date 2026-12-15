Para el entrenamiento de MLP en la mayoría de los casos se utiliza un **método de descenso del gradiente**, como el algoritmo de retropropagación.

Como se mostrará en el próximo capítulo, sin embargo, también pueden utilizarse **algoritmos evolutivos** para entrenar ARN — tanto para los pesos como (en el algoritmo NEAT) para la topología de la red. Los métodos evolutivos no necesitan para ello diferenciabilidad y trabajan directamente sobre la evaluación de la red (p. ej. la puntuación alcanzada en una simulación).

:::note{title="Estado de trabajo del material del curso"}
Las secciones "Entrenamiento de los pesos con AG" (incl. Enforced Sub-Populations) y "Otras codificaciones directas" (incl. CMA-ES) son actualmente aún marcadores de posición en el material original.
:::