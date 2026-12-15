Un'influenza essenziale sulle prestazioni di un GA ha la valutazione della funzione di fitness — essa è la parte specifica dell'applicazione dell'algoritmo. La funzione valuta l'idoneità di un candidato soluzione e restituisce un valore di fitness:

- Se il problema è formulato come **problema di minimizzazione**, si parla di **funzione di costo**.
- In caso di **massimizzazione** si parla di **funzione di fitness**.

Entrambi sono *funzioni obiettivo* (in inglese *objective function*):

```text
min_x f(x)  ⇒  f è funzione di costo o funzione obiettivo
max_x f(x)  ⇒  f è funzione di fitness o funzione obiettivo
```