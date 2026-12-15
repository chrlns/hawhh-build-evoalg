```text
Popolazione := {NP individui casuali, solo nodi per ingresso e uscita}
MENTRE criterio di arresto non soddisfatto
    Determina la fitness di ogni individuo nella popolazione
    Rimuovi individui con fitness = 0
    Dividi la popolazione in specie
    Scegli i migliori individui come élite
    Genera discendenti
    Mutazione: aggiungi casualmente Neuron-Gene o Connection-Gene
FINE MENTRE
```

In dettaglio:

- Da ogni individuo (genotipo) viene generata una RNA valutabile e valutata rispetto al set di dati di test. Se la fitness è minima (fitness = 0), l'individuo viene rimosso.
- La popolazione viene suddivisa in diverse specie in base a una misura di distanza e a una soglia. All'inizio l'intera popolazione appartiene a una sola specie e si diversifica nel corso dell'algoritmo.
- I migliori individui di una specie vengono protetti come élite per la generazione successiva.
- All'interno di ogni specie vengono generati discendenti — il concetto di specie garantisce che vengano **ricombinati solo individui compatibili**.
- Alla fine vengono inseriti nei genome casualmente Neuron-Gene o Connection-Gene. Le RNA generate temporaneamente vengono scartate; solo il genotipo sopravvive nel corso di una generazione.

:::note{title="Stato di lavoro dello script"}
Le sezioni "Indirect Encodings" (per esempio Cellular Encoding, HyperNEAT, Embryogeny basata su L-Sistema) nello script di riferimento sono attualmente ancora segnaposto.
:::