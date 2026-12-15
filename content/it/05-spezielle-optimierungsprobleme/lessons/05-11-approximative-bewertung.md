Finora si dava per scontato che la funzione di fitness sia definita in modo univoco. **Non deve essere così!** Valutazioni approssimative si presentano o diventano necessarie quando:

- la funzione di fitness **è rumorosa**,
- le soluzioni sono **dipendenti dal tempo o instabili**,
- il **calcolo è troppo laborioso**.

## Funzione di fitness rumorosa

Esempio banco di prova per motori: il consumo viene determinato tramite il peso del carburante prima/dopo il test; l'analisi degli scarichi (CO, CO₂) è più laboriosa. Frequenti nel processamento di **valori di misura** — ogni sensore è più o meno rumoroso (processi casuali).

Questione fondamentale: l'individuo è davvero così buono/cattivo, o solo per influenze casuali?

**Rimedio**: l'individuo viene **valutato più volte a momenti diversi e il valore di fitness viene mediato**.

## Soluzioni stabili

A volte è preferibile una soluzione subottimale ma più **stabile** (esempio auto-routing: il percorso un po' più lungo invece del tratto più corto, esposto al traffico). Nell'algoritmo si può testare con rumore artificiale sulle soluzioni stabili.

## Valutazioni che richiedono tempo

La funzione di fitness è critica per le prestazioni di un EA — soprattutto se è estremamente laboriosa o si basa su un'applicazione reale. Che fare?

- Usare EA che richiedono **il minor numero possibile di valutazioni della fitness** (per esempio le strategie evolutive).
- Usare una **cache** per individui già valutati.
- Usare un **modello** che approssima la funzione di fitness effettiva (valutazione della fitness basata sul modello: M(x) ≈ F(x), con aggiornamento regolare del modello tramite valutazioni reali).