Per l'addestramento di un MLP nella maggior parte dei casi si utilizza un **metodo di discesa del gradiente**, ad esempio l'algoritmo di backpropagation.

Come sarà mostrato nel prossimo capitolo, però anche gli **algoritmi evolutivi** possono essere utilizzati per addestrare le RNA — sia per i pesi sia (nell'algoritmo NEAT) per la topologia della rete. I metodi evolutivi non richiedono per questo differenziabilità e lavorano direttamente sulla valutazione della rete (per esempio il punteggio raggiunto in una simulazione).

:::note{title="Stato di lavoro dello script"}
Le sezioni "Addestramento dei pesi con GA" (incl. Enforced Sub-Populations) e "Altre codifiche dirette" (incl. CMA-ES) nello script di riferimento sono attualmente ancora segnaposto.
:::