## Valutazione tramite casi di test

Per molti problemi non può essere determinata in linea di principio alcuna funzione di valutazione universalmente valida.

Esempio: per una città dovrebbero essere impostati gli intervalli dei semafori in modo che in tutte le situazioni di traffico i tempi di attesa siano bassi. Sono disponibili dati da diverse situazioni di traffico, sulla cui base vengono simulati più cicli.

- Approccio intuitivo: ci limitiamo ai **casi di test**.
- Problema: l'EA ottimizza sui casi di test → **nessuna generalizzazione!**

## Algoritmo coevolutivo

- Popolazione P^(L) di **candidati soluzione** e popolazione P^(T) di **casi di test**.
- A ogni test un individuo viene valutato rispetto a un caso di test.
- Sia x ∈ [0, 1] la valutazione di un individuo rispetto a un test — allora **1 − x è la valutazione del test**.
- Le ultime v valutazioni vengono memorizzate nell'individuo e nel caso di test → **formazione della media**.
- Selezione basata sulla fitness di individuo e test.

Così nasce una pressione reciproca e un adattamento su entrambi i lati — uno schema tipico nei processi evolutivi pratici.