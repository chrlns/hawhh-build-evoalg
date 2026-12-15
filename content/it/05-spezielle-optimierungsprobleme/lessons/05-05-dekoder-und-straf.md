## Approccio del decodificatore

Nell'approccio del decodificatore si ottimizza su un **nuovo genotipo**; la decodifica del genotipo genera esclusivamente soluzioni valide nello spazio di ricerca originale.

:::note{title="Prerequisito: conoscibilità"}
La proprietà *conoscibilità* è assolutamente necessaria — i vincoli devono essere presenti come formula matematica.
:::

Esempio per Ω = [0, 6] × [0, 4] con la decodifica:

```text
dec(x, y) = (x, y)                                   se y < 1
dec(x, y) = (4/3 · (y − 1) + (7 − y)/6 · x,  y)      se y ≥ 1
```

## Funzioni di penalità

Idea: **punizione degli individui non validi** nella funzione di fitness.

Se la funzione di fitness per individui non validi non è eseguibile, allora:

```text
f̃(x) = f(x)            se x valido
f̃(x) = f'(x)           se x non valido
```

Altrimenti (fitness calcolabile):

```text
f̃(x) = f(x)            se x valido
f̃(x) = f(x) + penalità(x) se x non valido
```

È importante che un individuo non valido venga comunque valutato peggio di ogni individuo valido: per tutti gli x non validi e gli y validi vale `f̃(x) < max f̃(y)`, rispettivamente `f̃(y) è superiore a ogni x non valido`.