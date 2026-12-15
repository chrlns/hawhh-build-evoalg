Pour l’entraînement des MLP, on utilise dans la plupart des cas une **méthode de descente de gradient**, comme l’algorithme de rétropropagation (*backpropagation*).

Comme il est montré au chapitre suivant, on peut aussi utiliser des **algorithmes évolutionnaires** pour entraîner des RNA — aussi bien pour les poids que (avec l’algorithme NEAT) pour la topologie du réseau. Les méthodes évolutionnaires n’exigent aucune différentiabilité et travaillent directement sur l’évaluation du réseau (p. ex. le score atteint dans une simulation).

:::note{title="État d’avancement du script"}
Les sections « Entraînement des poids par algorithme génétique » (y compris Enforced Sub-Populations) et « Autres codages directs » (y compris CMA-ES) sont actuellement encore de simples espaces réservés dans le script de référence.
:::