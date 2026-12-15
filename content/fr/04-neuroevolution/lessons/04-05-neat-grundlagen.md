Les algorithmes évolutionnaires ont déjà été utilisés tôt pour optimiser les **poids de connexion** des RNA à structure fixe — par exemple avec Differential Evolution. Mais la **structure** (topologie) d’un RNA influence elle aussi la capacité et la facilité d’entraînement du réseau, même s’il est en principe possible qu’un RNA entièrement connecté doté d’une seule couche cachée approxime n’importe quelle fonction continue.

Une adaptation algorithmique de la topologie est également nécessaire parce que l’adaptation manuelle ne fonctionne que par essais et erreurs, ce qui représente un effort humain considérable. La classe d’algorithmes ou de RNA dans lesquels la **topologie ainsi que les poids** sont évolués s’appelle *Topology and Weight Evolving Artificial Neural Networks* (**TWEANNs**).

L’algorithme **NEAT** (*Neuroevolution of Augmenting Topologies*, Stanley & Miikkulainen, 2002) appartient à cette classe et utilise un **codage direct** pour représenter les nœuds et les connexions du RNA dans le génome. NEAT utilise pour cela **deux génomes séparés** pour les neurones et les connexions.

NEAT possède trois particularités essentielles :