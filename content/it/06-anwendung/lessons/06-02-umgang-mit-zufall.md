## Gli EA sono algoritmi stocastici

Gli algoritmi evolutivi sono dipendenti da numeri casuali — **ogni esecuzione è diversa**.

- Anche con una probabilità di successo piccola (ma maggiore di 0) qualcosa del genere è possibile: 10 volte insuccessi, poi al 11° tentativo successo!
- **Controlli il caso!**

## Seed fisso durante il debugging

Durante il debugging del codice dovrebbe impostare un **seed fisso** per il generatore di casualità (RNG).

- Con seed fisso ogni esecuzione ripete esattamente lo stesso sviluppo.
- Così può distinguere se i risultati scarsi derivano dall'algoritmo o dalla sfortuna nei numeri casuali.

:::note{title="Attenzione"}
I risultati ottenuti con una singola esecuzione (casuale) sono quasi privi di valore — confronti sempre più esecuzioni (vedi [simulazione Monte Carlo](06-10-monte-carlo-simulation.html)).
:::