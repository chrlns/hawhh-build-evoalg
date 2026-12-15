## Le théorème No-Free-Lunch

> « All optimization algorithms perform equally well when averaged over all possible problems. »
> — Wolpert et Macready, 1997

Pourquoi se soucier alors encore des algorithmes d’optimisation ?

- Pour **certains problèmes**, l’algorithme A peut être meilleur que l’algorithme B.
- Des affirmations générales comme « l’algorithme C est le meilleur algorithme évolutionnaire » sont difficiles à établir.
- DE (Differential Evolution) est-il par exemple meilleur que le hasard pur (random search) ? Le théorème NFL répond : en moyenne, **non** ! DE **peut** toutefois être meilleur pour certains problèmes — et peut-être même pour ceux qui nous intéressent typiquement.
- Il n’existe donc aucun algorithme meilleur que tous les autres pour **tous** les problèmes d’optimisation. Mais il existe un algorithme meilleur pour un **sous-ensemble défini** de problèmes.
- Notre tâche : **trouver des algorithmes évolutionnaires qui fonctionnent bien sur un ensemble défini de problèmes d’optimisation.**

## Délimiter correctement les affirmations

Celui qui teste des algorithmes uniquement sur un sous-ensemble de problèmes ne peut faire des affirmations **que sur ce sous-ensemble** :

- Pas **comme ça** : « Nous constatons donc que A est meilleur que B pour l’optimisation de fonctions. »
- Plutôt **comme ça** : « Nous constatons donc que A est meilleur que B pour l’optimisation des fonctions étudiées dans ce travail. »