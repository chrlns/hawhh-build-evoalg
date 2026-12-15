Fréquent en pratique : **l’optimum se déplace en fonction du temps**.

Exemple : l’itinéraire optimal pour un trajet en voiture change en cours de route, par exemple à cause d’un bouchon.

## Caractéristiques des changements

Comment l’optimum peut-il évoluer ?

- **Aucun changement** → statique, comme jusqu’ici.
- **Mouvement lentement errant** → l’optimum se déplace linéairement d’une petite différence par unité de temps.
- **Mouvement tournant** → l’optimum pivote autour d’un point déterminé.
- **Mouvements rapides**.
- **Changements brusques et importants** → l’optimum bondit à travers l’espace de recherche.

## Possibilités d’adaptation

- **Variation de la qualité** : la plage de valeurs de la fonction de fitness change.
- **Mémorisation implicite** : concept de diploïdie (jeu de chromosomes double) — un caractère est présent dans le génotype, mais ne s’exprime pas dans le phénotype (récessif).
- **Accouplement restreint** : les enfants doivent par exemple rester davantage dans la région de leurs parents, afin de favoriser une certaine convergence.
- **Variation locale** : la mutation produit de préférence des changements locaux.