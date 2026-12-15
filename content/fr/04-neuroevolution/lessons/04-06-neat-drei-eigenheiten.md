### 1. Topologie minimale (complexification)

NEAT initialise d’abord la population avec la complexité la plus faible possible : au début, les RNA n’ont qu’une couche d’entrée et une couche de sortie, dont le nombre de neurones est fixé par le cas d’application. L’algorithme **ajoute de nouveaux neurones et de nouvelles connexions lors de son étape de mutation**, de sorte qu’à chaque génération apparaissent des individus plus complexes et différents. Ce principe est appelé **complexification**.

### 2. Suivi des changements de topologie (Innovation Numbers)

Lorsqu’on fait évoluer des topologies différentes — donc un nombre différent de connexions et de neurones —, la question se pose de savoir comment combiner des segments de gènes qui appartiennent ensemble dans un vecteur unidimensionnel. NEAT résout ce problème avec une **innovation number** globale qui est attribuée à chaque gène nouvellement ajouté. Le numéro est aussi **hérité**, de sorte que des gènes concordants peuvent être retrouvés chez les descendants pour la fusion (croisement). Le nombre de gènes concordants détermine en outre la similarité entre les individus.

### 3. Espèces

Lorsque des RNA mutent dans NEAT et que leur complexité augmente, il est probable que la fitness **diminue d’abord**, avant que les poids soient entraînés à la nouvelle topologie. Pour que les individus mutés ne soient pas éliminés par des concurrents plus simples à cause de leur faiblesse initiale, NEAT introduit le concept d’**espèces** :

- Si des individus se ressemblent fortement (génome très similaire), ils sont regroupés dans une même espèce.
- L’héritage et la sélection n’ont lieu que **à l’intérieur d’une espèce**.
- Il est ainsi garanti que des individus topologiquement différents ne s’éliminent pas mutuellement, mais seulement des individus plus faibles de leur propre espèce.

Grâce à ce concept, une **coévolution** est possible dans NEAT : l’optimisation parallèle de différentes approches de solution sur de nombreuses générations.