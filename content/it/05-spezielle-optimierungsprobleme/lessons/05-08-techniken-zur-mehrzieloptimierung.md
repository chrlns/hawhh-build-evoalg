L'approccio ingenuo — ottimizzare le singole funzioni obiettivo una dopo l'altra — spesso non è sensato. Approcci tipici:

## Modifica della funzione di valutazione (metodi aggreganti)

- Decisione sull'importanza delle singole funzioni obiettivo tramite **fattori di ponderazione η_i**.
- Esempio **combinazione lineare**: `f(x) = Σ f_i(x) · η_i`
- Svantaggio: i fattori di ponderazione sono difficili da tarare, poiché non conosciamo preventivamente l'andamento della fronte di Pareto.

## Metodo min-max

Idea: concentrazione sulla funzione obiettivo che ha attualmente il **valore di funzione più alto** (la più lontana da un minimo):

```text
f(x) = max su i di f_i(x)
```

Per la normazione con fattori di ponderazione e valore obiettivo y_i*:

```text
f(x) = max su i di η_i · |f_i(x) − y_i*|
```

## Generazione vicino alla fronte di Pareto

- Approccio semplice: ottimizzazione multipla con funzioni obiettivo ponderate in modo diverso, per esempio `f(x) = η · f₁(x) + (1 − η) · f₂(x)`.
- Svantaggio: funziona bene solo per la forma **convessa** della fronte di Pareto (convessa = arcuata verso l'esterno).
- Miglioramento: l'**algoritmo VEGA** (*Vector Evaluated Genetic Algorithm*): selezione basata sulla fitness, ma in ogni caso solo su **una** funzione di fitness — per ciascuno dei k criteri vengono scelti k individui secondo la funzione corrispondente, poi vengono applicati i consueti operatori genetici. Svantaggio: la selezione preferisce i punti estremi.