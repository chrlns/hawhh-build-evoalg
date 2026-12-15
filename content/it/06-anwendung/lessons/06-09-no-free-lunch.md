## Il teorema No-Free-Lunch

> "All optimization algorithms perform equally well when averaged over all possible problems."
> — Wolpert e Macready, 1997

Perché allora farsi ancora pensieri sugli algoritmi di ottimizzazione?

- Per **problemi determinati** l'algoritmo A può essere migliore dell'algoritmo B.
- Affermazioni generali come "l'algoritmo C è il miglior EA" sono difficili.
- DE è, per esempio, migliore della scelta casuale (Random Search)? Il teorema NFL dice: in media **no**! DE **può** però essere migliore per problemi determinati — forse anche per quelli che ci interessano tipicamente.
- Quindi non esiste un algoritmo che sia migliore di ogni altro per **tutti** i problemi di ottimizzazione. Ma esiste un algoritmo che è migliore per un **sottoinsieme definito** di problemi.
- Il nostro compito: **trovare EA che funzionino bene su un insieme definito di problemi di ottimizzazione.**

## Delimitare correttamente le affermazioni

Chi testa gli algoritmi solo su un sottoinsieme di problemi può fare affermazioni **solo su questo sottoinsieme**:

- Così **non**: "Vediamo quindi che A è migliore di B per l'ottimizzazione di funzioni."
- Piuttosto **così**: "Vediamo quindi che A è migliore di B per l'ottimizzazione delle funzioni esaminate in questo lavoro."