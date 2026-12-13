## Approche par décodeur

Dans l’approche par décodeur, l’optimisation s’effectue sur un **nouveau génotype** ; le décodage du génotype ne produit exclusivement que des solutions valides dans l’espace de recherche initial.

:::note{title="Prérequis : la connaissance"}
La propriété *connaissance* est impérative — les conditions aux limites doivent être disponibles sous forme de formule mathématique.
:::

Exemple pour Ω = [0, 6] × [0, 4] avec le décodage :

```text
dec(x, y) = (x, y)                                   si y < 1
dec(x, y) = (4/3 · (y − 1) + (7 − y)/6 · x,  y)      si y ≥ 1
```

## Fonctions de pénalité

Idée : **punir les individus invalides** dans la fonction de fitness.

Si la fonction de fitness n’est pas exécutable pour les individus invalides, alors :

```text
f̃(x) = f(x)            si x est valide
f̃(x) = f'(x)           si x est invalide
```

Sinon (fitness calculable) :

```text
f̃(x) = f(x)             si x est valide
f̃(x) = f(x) + pénal(x)  si x est invalide
```

Il est important qu’un individu invalide soit, malgré la pénalité, évalué moins bien que n’importe quel individu valide : pour tout x invalide et tout y valide, `f̃(x) < max f̃(y)`, autrement dit `f̃(y)` est supérieur à tout x invalide.