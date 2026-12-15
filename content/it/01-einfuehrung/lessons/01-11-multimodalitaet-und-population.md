:::note{title="Unimodale? — La pratica è multimodale"}
Funzioni molto semplici con solo un estremo (unimodali) raramente si verificano nella pratica. Di solito vogliamo studiare funzioni **multimodali**, che possiedono più punti di estremo. Qui Hill Climbing arriva ai suoi limiti: per principio sceglie, a causa della strategia di ricerca locale, il minimo più vicino.
:::

Immagine: la funzione di Fletcher-Powell è un esempio di funzione di test multimodale con molti minimi locali.

![Funzione di Fletcher-Powell, rappresentazione tridimensionale con molti minimi locali](../assets/media/fletcher_powell.png)

Ritorniamo all'immagine dell'alpinista: supponiamo che l'alpinista non sia in viaggio da solo, ma in un gruppo più grande. Idealmente tutti saltano con il paracadute distribuiti uniformemente su tutta la catena montuosa. Se poi ognuno esegue per proprio conto l'algoritmo dell'alpinista, atterrano (se ci sono più montagne) su cime diverse. Alla fine confrontano solo i valori dei propri altimetri.

Trasportato agli algoritmi: non partiamo da un singolo punto (casuale) iniziale, ma da più punti iniziali, distribuiti possibilmente uniformemente su tutto lo spazio di ricerca. Questi punti nello spazio di ricerca si chiamano, in riferimento alla biologia, **individui** (o, più matematicamente: *candidati soluzione*), e il loro insieme **popolazione**. Gli EA combinano il principio fondamentale dell'adattamento iterativo della soluzione con l'idea di popolazione — a breve altro a riguardo nei [principi fondamentali](01-12-iterative-anpassung-und-population.html).