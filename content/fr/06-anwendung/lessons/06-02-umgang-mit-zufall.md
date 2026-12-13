## Les algorithmes évolutionnaires sont stochastiques

Les algorithmes évolutionnaires dépendent de nombres aléatoires — **chaque exécution est différente**.

- Même avec une probabilité de succès faible (mais supérieure à 0), de tels événements sont possibles : 10 échecs de suite, puis un succès au 11e essai !
- **Contrôlez le hasard !**

## Graine fixe lors du débogage

Lors du débogage du code, vous devriez fixer une **graine** (seed) pour le générateur de nombres aléatoires (RNG).

- Avec une graine fixe, chaque exécution reproduit exactement la même évolution.
- Vous pouvez ainsi distinguer si de mauvais résultats proviennent de l’algorithme ou de la malchance liée aux nombres aléatoires.

:::note{title="Attention"}
Les résultats obtenus avec une seule exécution (aléatoire) sont presque sans valeur — comparez toujours plusieurs exécutions (voir [simulation de Monte-Carlo](06-10-monte-carlo-simulation.html)).
:::