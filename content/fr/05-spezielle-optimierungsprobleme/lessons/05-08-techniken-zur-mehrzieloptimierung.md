L’approche naïve — optimiser les fonctions objectif une par une — n’est souvent pas pertinente. Approches typiques :

## Modification de la fonction d’évaluation (méthodes agrégatives)

- Choix de l’importance des différentes fonctions objectif au moyen de **facteurs de pondération η_i**.
- Exemple de **combinaison linéaire** : `f(x) = Σ f_i(x) · η_i`
- Inconvénient : les facteurs de pondération sont difficiles à étalonner, car nous ne connaissons pas à l’avance la forme du front de Pareto.

## Méthode mini-max

Idée : se concentrer sur la fonction objectif qui présente actuellement la **valeur la plus élevée** (la plus éloignée d’un minimum) :

```text
f(x) = max sur i de f_i(x)
```

Pour la normalisation avec facteurs de pondération et valeur cible y_i* :

```text
f(x) = max sur i de η_i · |f_i(x) − y_i*|
```

## Génération de solutions proches du front de Pareto

- Approche simple : optimisations multiples avec des fonctions objectif pondérées différemment, par ex. `f(x) = η · f₁(x) + (1 − η) · f₂(x)`.
- Inconvénient : ne fonctionne bien que pour une forme **convexe** du front de Pareto (convexe = bombé vers l’extérieur).
- Amélioration : l’**algorithme VEGA** (*Vector Evaluated Genetic Algorithm*) : sélection basée sur la fitness, mais portant à chaque fois sur **une seule** fonction de fitness — pour chacun des k critères, k individus sont choisis selon la fonction correspondante, puis les opérateurs génétiques habituels sont appliqués. Inconvénient : la sélection favorise les points extrêmes.