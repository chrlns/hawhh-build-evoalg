## La aplicación

Objetivo: **detectar posturas corporales dañinas** — captadas sensorialmente con un **traje de motion capture inercial**.

¿Por qué se necesita automatización? La observación manual no es fiable:

- **OWAS** (Ovako Working Posture Analysing System) evalúa una postura corporal en **tres categorías: brazos, espalda, piernas**.
- Intervalo de evaluación: cada **30–60 segundos**.
- La fiabilidad entre observadores se determinó en el marco de un estudio preliminar [Lins 2020]. Los valores de comparación de [Diego-Maz and Alcaide-Marzal 2014] muestran grandes fluctuaciones — por ejemplo, en las piernas solo un 66 % a 98 % de coincidencia entre observadores.

## Enfoque: modelo de clasificación con NEAT

En lugar de la evaluación manual OWAS, entrena un **modelo de clasificación neuroevolutivo**: una red entrenada con **NEAT** asigna los datos del traje a posturas corporales (compare el [algoritmo NEAT](04-07-neat-algorithmus.html)).

## Discusión

Los resultados de la clasificación son mejorables. Posibles razones:

- contradicciones en los datos,
- datos demasiado escasos,
- errores del traje y de calibración,
- los pliegues de la ropa.

Enfoques para la mejora:

- más datos …
- modelar constraints en el esqueleto,
- clasificadores binarios.

* Trabajo de fin de grado de Tobias Bossert, Universidad de Oldenburg.