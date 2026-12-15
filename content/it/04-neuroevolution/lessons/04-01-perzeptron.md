Le reti neurali artificiali (RNA) sono ispirate alle reti neurali biologiche, come si trovano nel cervello dei vertebrati. Le RNA — così come i loro modelli biologici — sono costituite da **neuroni**, che sono collegati tra loro tramite **sinapsi**.

Per una prima modellazione semplice di un neurone serve il **perceptrone**, presentato alla fine degli anni Cinquanta da Frank Rosenblatt. Il perceptrone possiede *n* ingressi; ogni connessione in ingresso è ponderata con un peso reale `w_i`.

Un perceptrone calcola la somma ponderata con `w` dei suoi *n* ingressi `x`:

```text
z = Σ (i=1..n) w_i · x_i  =  wᵀ · x
```

L'uscita `h` del perceptrone è il risultato dell'applicazione della **funzione di attivazione** `f` sulla somma ponderata:

```text
h = f(z)
```

:::figure{src="perzeptron.svg" alt="Perceptron: somma ponderata degli ingressi, inviata tramite la funzione di attivazione f"}
:::
