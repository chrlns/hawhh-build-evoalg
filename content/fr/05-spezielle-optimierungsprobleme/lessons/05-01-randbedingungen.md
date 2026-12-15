Les **conditions aux limites** (en anglais *constraints*) restreignent en outre le domaine des solutions possibles. Ce sont un critère supplémentaire, en plus de la fonction d’évaluation `f`, qui sert à juger les candidats-solutions.

Pour un espace de recherche Ω donné, une condition aux limites est au moins une fonction de la forme :

```text
rand: Ω → {true, false}
```

Pourquoi « au moins » ? Parce qu’il peut aussi exister des fonctions de conditions aux limites qui indiquent *à quel point* la condition aux limites a été violée.

## Conditions aux limites dures et souples

- **Condition aux limites dure** : elle doit impérativement être satisfaite → les individus qui ne la satisfont pas sont souvent **invalides**.
- **Condition aux limites souple** : elle devrait être satisfaite → les individus qui ne la satisfont pas restent néanmoins **valides**.

## Exemple : une entreprise industrielle

Un planning d’occupation des machines doit être optimisé — quelle machine produit quelle pièce et quand ?

- *Condition aux limites dure* : l’ordre doit être respecté, par exemple percer d’abord les trous de vis et ne monter les vis qu’ensuite.
- *Condition aux limites souple* : le temps d’inactivité de chaque machine devrait rester inférieur à 10 minutes.