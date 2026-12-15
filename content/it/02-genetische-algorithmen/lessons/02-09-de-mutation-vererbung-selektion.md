Per ogni generazione viene eseguito un passo di mutazione per ogni individuo. Da più individui della generazione attuale viene generato un vettore mutato `v`. Storn e Price indicano nel loro articolo originale sul DE il seguente passo di mutazione:

```text
v_{i,G+1} = x_{r1,G} + F · (x_{r2,G} − x_{r3,G})
```

con `v` come individuo mutato e `r1, r2, r3 ∈ {1, 2, …, NP}` scelti casualmente con `r1 ≠ r2 ≠ r3 ≠ i`.

`F ∈ (0, 2]` è un **fattore di ponderazione** (o ampiezza del passo), che determina con quale quota la differenza dei due vettori `r2` e `r3` entra nel vettore mutato — da qui anche il nome *Differential* Evolution.

Nel passo di ereditarietà il vettore mutato `v` viene utilizzato insieme all'individuo attuale `x` per generare un **vettore di test** (in inglese *trial vector*) `u`. In fondo si decide casualmente quali parametri di un individuo nella generazione successiva vengono mantenuti:

- Per ogni parametro `j` viene scelta un numero casuale `r ∈ [0,1]`.
- Se `r ≤ CR`, il parametro viene scelto dal **mutante**, altrimenti dall'**individuo originale**.
- `CR ∈ [0, 1]` è la *Crossover Rate*, uno degli iperparametri dell'algoritmo.
- Inoltre si garantisce che almeno un parametro provenga dal mutante (un indice `j` scelto casualmente viene sempre adottato da `v`).

Il passo di selezione decide quale individuo viene trasmesso alla generazione successiva, facendolo valutare dalla funzione di costo:

```text
c_x := f(x_{i,G})        (costo dell'individuo attuale)
c_u := f(u_{i,G+1})      (costo del vettore di test)
```

Se `c_u < c_x`, il nuovo individuo `u` viene trasmesso alla generazione successiva, altrimenti resta `x`. Così si garantisce che **DE converge a una soluzione** (a differenza del GA classico senza elitismo).