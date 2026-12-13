Jusqu’ici, on supposait que la fonction de fitness est définie de manière univoque. **Ce n’est pas nécessairement le cas !** Des évaluations approximatives apparaissent ou deviennent nécessaires lorsque :

- la fonction de fitness **bruite**,
- les solutions sont **dépendantes du temps ou instables**,
- le **calcul est trop coûteux**.

## Fonction de fitness bruitée

Exemple du banc d’essai de moteurs : la consommation est déterminée par le poids du carburant avant/après le test ; l’analyse des gaz d’échappement (CO, CO₂) est plus coûteuse. Phénomène fréquent lors du traitement de **valeurs mesurées** — chaque capteur bruite plus ou moins (procédus aléatoires).

Question fondamentale : l’individu est-il vraiment aussi bon ou aussi mauvais, ou ne l’est-il que sous l’effet d’influences fortuites ?

**Remède** : l’individu est **évalué plusieurs fois à différents moments et la valeur de fitness est moyennée**.

## Solutions stables

Il faut parfois préférer une solution sous-optimale mais **plus stable** (exemple de routage automobile : l’itinéraire un peu plus long plutôt que le trajet plus court mais exposé aux bouchons). Dans l’algorithme, on peut tester la stabilité des solutions au moyen d’un bruit artificiel.

## Évaluations coûteuses en temps

La fonction de fitness est critique pour les performances d’un algorithme évolutionnaire — surtout si elle est extrêmement coûteuse ou fondée sur une application réelle. Que faire ?

- Utiliser des algorithmes évolutionnaires nécessitant **le moins d’évaluations de fitness possible** (par ex. les stratégies évolutionnaires).
- Utiliser un **cache** pour les individus déjà évalués.
- Utiliser un **modèle** qui approche la fonction de fitness réelle (évaluation de fitness basée sur un modèle : M(x) ≈ F(x), avec une mise à jour régulière du modèle par de véritables évaluations).