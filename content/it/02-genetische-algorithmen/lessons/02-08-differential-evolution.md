L'**algoritmo di Differential Evolution** (DE) è un algoritmo genetico di ottimizzazione generico, che lavora particolarmente bene con **funzioni di costo non lineari e non differenziabili**.

Come la maggior parte degli algoritmi evolutivi, il DE è basato su popolazioni e ottimizza gli individui *D*-dimensionali della popolazione attraverso più generazioni:

```text
x_{i,G}   con  i = 1..NP,  G = 1..G_max
```

Così, in ogni generazione, vengono ottimizzati *NP* individui nell'arco di fino a *G_max* generazioni. Anche il DE consta dei singoli passi **mutazione, ereditarietà e selezione**, dove i singoli passi presentano differenze marcate rispetto al GA classico.

```text
Richiede: F ∈ (0, 2]     (fattore di ponderazione / ampiezza del passo)
Richiede: CR ∈ (0, 1]    (Crossover Rate)
Popolazione := {NP individui casuali x_i}
MENTRE criterio di arresto non soddisfatto
    PER ogni x_i
        Muta x_i con F e con x_r1, x_r2, x_r3 scelti casualmente in v_i
        Genera vettore di test u_i da v_i con CR
        SE f(u_i) < f(x_i)
            x_i := u_i
        FINE SE
    FINE PER
FINE MENTRE
```