Abandonemos la imagen del montañista y formulemos el algoritmo de manera general. Sea `f` una función **unimodal** con `f: ℝⁿ → ℝ`, para la cual se busca un `x` tal que `f(x)` sea mínima. Formulamos el problema como problema de minimización: min<sub>x</sub> `f(x)` — de forma intuitiva, no buscamos la cumbre, sino el valle más profundo.

La variante *steepest descent hill climbing* da en cada dimensión un pequeño paso aleatorio en el rango ±ε y elige la dirección del descenso más pronunciado:

```text
x₀ := x ∈ ℝⁿ
ε    := tamaño de paso pequeño
MIENTRAS no se cumpla la condición de parada
    PARA q en [1, n]           // paso pequeño en cada dirección
        ξ ~ U(−ε, ε)          // tamaño de paso pequeño aleatorio
        x_q := x₀
        x_q[q] := x_q[q] + ξ
    FIN PARA
    x* := ARGMIN sobre todos los x_q de f(x_q)   // descenso más pronunciado
    SI f(x*) < f(x₀)
        x₀ := x*               // dirección de descenso encontrada
    SENÓN
        Parada: (mínimo local) alcanzado
        x₀ podría fijarse de nuevo al azar para continuar en otro lugar
    FIN SI
FIN MIENTRAS
```

La heurística reside en la elección del **tamaño de paso** ε: los pasos muy pequeños alcanzan el mínimo con más precisión, pero necesitan muchas iteraciones. Los pasos demasiado grandes pueden saltarse el objetivo, pero se acercan más rápido al mínimo. Son posibles numerosas mejoras, p. ej. un ajuste dinámico del tamaño de paso o la selección aleatoria de dimensiones individuales.