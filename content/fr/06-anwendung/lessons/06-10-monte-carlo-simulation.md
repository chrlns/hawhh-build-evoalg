## Une seule exécution ne suffit pas !

Lorsque l’on compare deux algorithmes sur la base d’exécutions uniques (par exemple les coûts du meilleur individu par génération), la conclusion **n’est pas valide** — à cause de la nature stochastique des algorithmes évolutionnaires, chaque exécution est différente.

**Simulation de Monte-Carlo** : l’expérience est répétée *n* fois avec de **nouveaux nombres aléatoires**. Ce n’est qu’ainsi que les algorithmes peuvent être comparés de manière significative.

## Métriques de comparaison

À partir des *n* répétitions, on peut déterminer entre autres :

- **Moyenne arithmétique**
- **Variance**
- **Best case**
- **Worst case**

## Taux de réussite (success rate)

Le taux de réussite mesure le pourcentage de simulations réussies, c’est-à-dire celles qui trouvent une valeur en dessous d’un **seuil donné**.

- Le choix (arbitraire) du seuil et du nombre d’exécutions **influence** le taux de réussite.
- Un nombre d’exécutions irréalistement élevé est nécessaire pour obtenir une estimation fiable.
- Le taux de réussite à lui seul n’a **pas de valeur informative suffisante** et devrait être complété par d’autres métriques.

## Nombres aléatoires

- La compréhension des générateurs de nombres aléatoires est essentielle pour des résultats de simulation valides.
- Le générateur de nombres aléatoires influence la performance de l’algorithme évolutionnaire. Mais : la qualité du générateur **ne corréle pas nécessairement** avec la qualité de la solution trouvée — cela dépend du problème et de l’algorithme.
- La plupart des nombres aléatoires sont **pseudo-aléatoires** et générés par des algorithmes déterministes. (Les algorithmes évolutionnaires sont-ils vraiment stochastiques dans ce cas ?)