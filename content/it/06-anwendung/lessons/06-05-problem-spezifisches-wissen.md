## Global optimizer, ma non alla cieca

Gli EA sono **ottimizzatori globali** e non necessitano di un modello del problema. Ciononostante può essere vantaggioso tenere conto di **informazioni specifiche del problema**, per esempio:

- la dimensione dello spazio di ricerca,
- i vincoli (confronti [vincoli](05-01-randbedingungen.html)).

## Strategie di ricerca locale

Le strategie di ricerca locale possono migliorare il risultato:

- L'**EA cerca grossolanamente** (ricerca globale).
- Un **algoritmo specifico del problema (locale) fa il fine tuning**.

Sfrutti la conoscenza che ha del problema!