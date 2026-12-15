Gli algoritmi evolutivi sono stati utilizzati già presto per ottimizzare i **pesi di connessione** di RNA con struttura fissa — per esempio con Differential Evolution. Ma anche la **struttura** (topologia) di una RNA ha influenza sulla performanza e sulla addestrabilità della rete, anche se in principio una RNA completamente connessa con un solo Hidden Layer può approssimare ogni funzione continua.

Un adattamento algoritmico della topologia è necessario anche perché l'adattamento manuale funziona solo per tentativi e così comporta un notevole sforzo umano. La classe degli algoritmi oppure delle RNA in cui evolvono sia **la topologia sia i pesi** si chiama *Topology and Weight Evolving Artificial Neural Networks* (**TWEANNs**).

L'algoritmo **NEAT** (*Neuroevolution of Augmenting Topologies*, Stanley & Miikkulainen, 2002) appartiene a questa classe e utilizza la **codifica diretta** per rappresentare i nodi e le connessioni della RNA nel genoma. NEAT usa a questo scopo **due genome separati** per neuroni e connessioni.

NEAT possiede tre particolarità essenziali: