### 1. Topologia minima (complessificazione)

NEAT inizializza la popolazione dapprima con la complessità più piccola possibile: le RNA hanno all'inizio solo uno strato di ingresso e uno strato di uscita, il cui numero di neuroni è prefissato dal caso d'applicazione. L'algoritmo **aggiunge nel suo passo di mutazione nuovi neuroni e nuove connessioni**, così che con ogni generazione nascono individui più complessi e diversi. Questo principio viene chiamato **complessificazione** (in inglese *complexification*).

### 2. Tracciamento delle modifiche della topologia (Innovation Numbers)

Quando evolvono topologie diverse — cioè un numero diverso di connessioni e neuroni — si pone la questione di come sezioni di geni correlate possano essere combinate in un vettore monodimensionale. NEAT risolve il problema con una **Innovation Number** globale, che viene assegnata a ogni gene appena aggiunto. Il numero viene anche **ereditato**, così che nei discendenti possono essere trovati geni corrispondenti per la fusione (crossover). Il numero di geni corrispondenti determina inoltre la somiglianza tra individui.

### 3. Specie

Quando in NEAT le RNA mutano e la loro complessità aumenta, è probabile che la fitness **dapprima diminuisca**, prima che i pesi siano addestrati sulla nuova topologia. Perché gli individui mutati non vengano soppiantati a causa della loro iniziale debolezza da concorrenti più semplici, NEAT introduce il concetto di **specie**:

- Se gli individui si somigliano molto (genoma molto simile), vengono raggruppati in una specie.
- Ereditarietà e selezione avvengono solo **all'interno di una specie**.
- Così si garantisce che individui topologicamente diversi non si soppiantino a vicenda, ma solo esemplari più deboli della propria specie.

Con questo concetto in NEAT è possibile la **coevoluzione**: l'ottimizzazione parallela di diversi approcci alla soluzione attraverso molte generazioni.