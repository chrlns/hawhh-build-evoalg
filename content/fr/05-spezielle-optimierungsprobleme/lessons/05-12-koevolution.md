## Évaluation par cas de test

Pour de nombreux problèmes, aucune fonction d’évaluation généralement valable ne peut être déterminée du tout.

Exemple : pour une ville, les intervalles des feux de circulation doivent être réglés de sorte que les temps d’attente soient faibles dans toutes les situations de circulation. Des données provenant de différentes situations de circulation sont disponibles, sur la base desquelles plusieurs cycles sont simulés.

- Approche intuitive : nous nous limitons aux **cas de test**.
- Problème : l’algorithme évolutionnaire optimise pour les cas de test → **aucune généralisation !**

## Algorithme coévolutionnaire

- Population P^(L) de **candidats-solutions** et population P^(T) de **cas de test**.
- À chaque test, un individu est évalué par rapport à un cas de test.
- Soit x ∈ [0, 1] l’évaluation d’un individu par rapport à un test — alors **1 − x est l’évaluation du test**.
- Les v dernières évaluations sont stockées dans l’individu et le cas de test → **calcul de la moyenne**.
- Sélection basée sur la fitness de l’individu et du test.

C’est ainsi que se créent une pression mutuelle et une adaptation des deux côtés — un schéma typique dans les processus évolutifs pratiques.