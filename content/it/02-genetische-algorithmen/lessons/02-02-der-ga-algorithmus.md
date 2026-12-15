L'algoritmo genetico fondamentale si può scrivere come pseudocodice (secondo Simon, *Evolutionary Optimization Algorithms*):

```text
Richiede: tasso di mutazione p_m
Popolazione := {NP individui casuali x_i}
MENTRE criterio di arresto non soddisfatto
    Determina la fitness f(x_i) di ogni individuo nella popolazione
    Figli := {}
    MENTRE |Figli| < |Popolazione|
        Scegli coppia (x_j, x_k) dalla popolazione per la riproduzione
        Genera figli v1, v2 da x_j, x_k
        Figli := Figli ∪ {(v1, v2)}
    FINE MENTRE
    Muta casualmente i figli con probabilità p_m
    Popolazione := Figli
FINE MENTRE
```

:::figure{src="ga-ablauf.svg" alt="Svolgimento dell'algoritmo genetico: inizializzare la popolazione, valutare l'adeguatezza, selezionare, ricombinare, mutare — fino al criterio di arresto"}
:::

L'algoritmo mostrato è non specifico per molte delle operazioni utilizzate — di seguito esaminiamo le singole decisioni.
