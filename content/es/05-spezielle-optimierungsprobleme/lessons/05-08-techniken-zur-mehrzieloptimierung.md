El enfoque ingenuo — optimizar funciones objetivo individuales una tras otra — a menudo no es sensato. Enfoques típicos:

## Modificación de la función de evaluación (métodos agregadores)

- Decisión sobre la importancia de las funciones objetivo individuales mediante **factores de ponderación η_i**.
- Ejemplo **combinación lineal**: `f(x) = Σ f_i(x) · η_i`
- Desventaja: los factores de ponderación son difíciles de calibrar, ya que no conocemos de antemano el curso del frente de Pareto.

## Método minimax

Idea: concentración en la función objetivo que tiene actualmente el **valor de función más alto** (la más alejada de un mínimo):

```text
f(x) = max sobre i de f_i(x)
```

Para normalizar con factores de ponderación y valor objetivo y_i*:

```text
f(x) = max sobre i de η_i · |f_i(x) − y_i*|
```

## Generación cercana al frente de Pareto

- Enfoque sencillo: optimización múltiple con funciones objetivo ponderadas de forma diferente, p. ej. `f(x) = η · f₁(x) + (1 − η) · f₂(x)`.
- Desventaja: solo funciona bien para la forma **convexa** del frente de Pareto (convexo = abombado hacia fuera).
- Mejora: el **algoritmo VEGA** (*Vector Evaluated Genetic Algorithm*): selección basada en aptitud, pero en cada caso solo sobre **una** función de aptitud — para cada uno de los k criterios se eligen k individuos según la función correspondiente, y luego se aplican los operadores genéticos habituales. Desventaja: la selección favorece los puntos extremos.