El **algoritmo de Differential Evolution** (DE) es un algoritmo genético de optimización genérico que trabaja especialmente bien con **funciones de coste no lineales y no diferenciables**.

Como la mayoría de los algoritmos evolutivos, DE se basa en poblaciones y optimiza a lo largo de varias generaciones a los individuos de dimensión *D* de la población:

```text
x_{i,G}   con  i = 1..NP,  G = 1..G_max
```

Así, en cada generación se optimizan *NP* individuos a lo largo de hasta *G_max* generaciones. DE también consta de los pasos individuales **mutación, herencia y selección**, donde los pasos individuales presentan diferencias claras respecto al AG clásico.

```text
Requiere: F ∈ (0, 2]     (factor de ponderación / tamaño de paso)
Requiere: CR ∈ (0, 1]    (tasa de cruce)
Population := {NP individuos aleatorios x_i}
MIENTRAS no se cumpla el criterio de parada
    PARA cada x_i
        Muta x_i con F y x_r1, x_r2, x_r3 elegidos al azar en v_i
        Genera vector de prueba u_i a partir de v_i con CR
        SI f(u_i) < f(x_i)
            x_i := u_i
        FIN SI
    FIN PARA
FIN MIENTRAS
```