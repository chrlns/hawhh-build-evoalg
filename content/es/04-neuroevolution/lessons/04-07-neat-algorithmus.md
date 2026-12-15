```text
Population := {NP individuos aleatorios, solo nodos de entrada y salida}
MIENTRAS no se cumpla el criterio de parada
    Determina la aptitud de cada individuo de la Population
    Elimina individuos con aptitud = 0
    Divide la Population en especies
    Elige los mejores individuos como elite
    Genera descendencia
    Mutación: añade aleatoriamente genes de neurona o de conexión
FIN MIENTRAS
```

En detalle:

- De cada individuo (genotipo) se genera una ARN evaluable y se evalúa contra el conjunto de datos de prueba. Si la aptitud es mínima (aptitud = 0), el individuo se elimina.
- La población se divide en diferentes especies según una medida de distancia y un valor umbral. Al principio, toda la población pertenece a una especie y se diversifica a lo largo del algoritmo.
- Los mejores individuos de una especie se protegen como elite para la siguiente generación.
- Dentro de cada especie se genera descendencia — el concepto de especie asegura que solo se **recombinián individuos compatibles**.
- Al final se insertan al azar genes de neurona o de conexión en los genomas. Las ARN generadas temporalmente se descartan; solo el genotipo perdura a lo largo de una ejecución generacional.

:::note{title="Estado de trabajo del material del curso"}
Las secciones "Indirect Encodings" (p. ej. Cellular Encoding, HyperNEAT, embriogenia basada en sistemas L) son actualmente aún marcadores de posición en el material original.
:::