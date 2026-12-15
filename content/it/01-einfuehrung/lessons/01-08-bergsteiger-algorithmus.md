:::figure{src="hillclimbing-lokale-optima.svg" alt="Paesaggio di adeguatezza con diversi ottimi locali e un ottimo globale: la salita a gradino resta bloccata sull'ottimo locale"}
:::

```text
MENTRE cima non raggiunta
    SCEGLI direzione con pendenza più elevata
    SCORRI passo nella direzione scelta
FINE MENTRE
```

Questo algoritmo giunge a una conclusione, a condizione che esista effettivamente una cima: in ogni passo scegliamo la direzione che ci avvicina alla cima. Su un piano infinito senza alcun rialzo l'approccio non funzionerebbe comunque.

La descrizione è però imprecisa: come sappiamo quando siamo arrivati in cima? E come scegliamo la direzione con la pendenza più elevata? Girare in ogni direzione possibile e verificare la pendenza sarebbe laborioso e lento.

Un'alternativa: appena abbiamo trovato una direzione con una pendenza positiva qualsiasi, continuiamo semplicemente a camminare e scegliamo una nuova direzione solo quando nella direzione attuale non si sale più. Invece della ricerca esaustiva basta che la nuova direzione sia *grossolanamente* migliore — la accettiamo anche se non è ottimale. Questo si chiama **euristica**. Una nuova direzione la possiamo scegliere casualmente (*randomizzazione*) oppure derivarla dalla direzione attuale.

```text
MENTRE esiste una direzione d con pendenza positiva
    SCORRI n passi nella direzione scelta
    SCEGLI euristicamente una nuova direzione d_h con pendenza(d_h) > pendenza(d)
    d := d_h
FINE MENTRE
```
