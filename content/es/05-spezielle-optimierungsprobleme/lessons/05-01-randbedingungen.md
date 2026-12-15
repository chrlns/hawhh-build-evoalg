**Las restricciones** (en inglés, *constraints*) limitan adicionalmente el área de las soluciones posibles. Son un criterio adicional junto a la función de evaluación `f` con el que se juzga a los candidatos a solución.

Para un espacio de búsqueda Ω dado, una restricción es como mínimo una función de la forma:

```text
rand: Ω → {true, false}
```

¿Por qué "como mínimo"? Porque puede haber funciones de restricción que indiquen *con qué intensidad* se ha violado la restricción.

## Restricciones duras y suaves

- **Restricción dura**: debe cumplirse sí o sí → los individuos que no la cumplen suelen ser **inválidos**.
- **Restricción suave**: se desea que se cumpla → los individuos que no la cumplen siguen siendo **válidos**.

## Ejemplo: planta industrial

Se quiere optimizar un plan de ocupación de máquinas — ¿qué máquina produce qué y cuándo?

- *Restricción dura*: se debe respetar el orden, p. ej. primero taladrar los agujeros para los tornillos y solo después montar los tornillos.
- *Restricción suave*: el tiempo de inactividad de cada máquina debería estar por debajo de 10 minutos.