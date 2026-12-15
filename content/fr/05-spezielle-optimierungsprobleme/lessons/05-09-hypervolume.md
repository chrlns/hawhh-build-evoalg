Quelle est la qualité d’une approximation du front de Pareto ? Un critère à cet effet est l’**hypervolume**.

Étant donné m points de l’approximation P_f du front de Pareto, avec des valeurs de fonction à k dimensions f(x_j). Alors :

```text
S(P_f) = Σ (j=1..m)  Π (i=1..k)  f_i(x_j)
```

Pour un problème de minimisation : **plus l’hypervolume est petit, meilleure est** l’approximation du front de Pareto.

Exemple : P_f = {[1, 5], [2, 3], [5, 1]} → 1·5 + 2·3 + 5·1 = 5 + 6 + 5 = **16**.

## Améliorations

- Problème : qu’arrive-t-il pour m = 0 ? Plus de points = moins bon ?
- Amélioration 1 : **normaliser l’hypervolume par le nombre de points**.
- Amélioration 2 : déterminer l’hypervolume par rapport à un autre **point de référence r** — pour les problèmes de minimisation, l’hypervolume est alors **maximisé**.