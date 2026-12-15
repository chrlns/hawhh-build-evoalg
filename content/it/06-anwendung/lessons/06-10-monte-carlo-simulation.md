## Una singola esecuzione non basta!

Si confrontano due algoritmi sulla base di esecuzioni singole (per esempio dei costi del miglior individuo per generazione), allora l'affermazione **non è corretta** — a causa della natura stocastica degli EA ogni esecuzione è diversa.

**Simulazione Monte Carlo**: l'esperimento viene ripetuto *n* volte con **nuovi numeri casuali**. Solo allora gli algoritmi possono essere confrontati in modo sensato.

## Metriche di confronto

Dalle *n* ripetizioni si possono determinare tra l'altro:

- **Media aritmetica**
- **Varianza**
- **Best Case**
- **Worst Case**

## Tasso di successo (Success Rate)

Il tasso di successo misura la percentuale di simulazioni riuscite, in cui viene trovato un valore al di sotto di una **soglia**.

- La scelta (arbitraria) della soglia e del numero di esecuzioni **influenza** il tasso di successo.
- È necessario un numero di esecuzioni irrealisticamente grande per ottenere una stima affidabile.
- Il tasso di successo da solo fornisce **un potere informativo non sufficiente** e dovrebbe essere integrato con altre metriche.

## Numeri casuali

- La comprensione dei generatori di casualità è decisiva per risultati di simulazione EA validi.
- Il generatore di casualità influenza la prestazione dell'EA. Ma: la qualità del generatore di casualità **non correla necessariamente** con la qualità della soluzione dell'EA — questo dipende dal problema e dall'algoritmo.
- La maggior parte dei numeri casuali è **pseudo-casuale** e viene generata con algoritmi deterministici. (Gli EA sono allora davvero algoritmi stocastici?)