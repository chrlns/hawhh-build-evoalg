## L'applicazione

Obiettivo: **riconoscere le posture corporali dannose** — rilevate sensoricamente con una **tuta per motion capture inerziale**.

Perché è necessaria l'automatismo? L'osservazione manuale non è affidabile:

- **OWAS** (Ovako Working Posture Analysing System) valuta una postura corporea in **tre categorie: braccia, schiena, gambe**.
- Intervallo di valutazione: ogni **30–60 secondi**.
- L'affidabilità tra osservatori è stata determinata nell'ambito di uno studio preliminare [Lins 2020]. Valori di confronto da [Diego-Maz and Alcaide-Marzal 2014] mostrano grandi oscillazioni — per esempio per le gambe solo dal 66 % al 98 % di corrispondenza tra osservatori.

## Approccio: modello di classificazione con NEAT

Invece della valutazione OWAS manuale, addestrato un **modello di classificazione neuroevolutivo**: una rete addestrata con **NEAT** assegna i dati della tuta alle posture corporeali (confronti [algoritmo NEAT](04-07-neat-algorithmus.html)).

## Discussione

I risultati della classificazione sono migliorabili. Possibili motivi:

- contraddizioni nei dati,
- troppi pochi dati,
- errori della tuta e errori di calibrazione,
- pieghettatura dei vestiti.

Approcci per il miglioramento:

- più dati …
- modellare i constraints nello scheletro,
- classificatori binari.

* Tesi di bachelor di Tobias Bossert, Uni Oldenburg.