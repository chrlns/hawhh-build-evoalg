:::figure{src="hillclimbing-lokale-optima.svg" alt="Paysage d'adaptation avec plusieurs optima locaux et un optimum global : la montée locale reste bloquée sur l'optimum local"}
:::

```text
TANT QUE sommet pas atteint
    CHOISIS direction avec la pente la plus forte
    MARCHE pas dans la direction choisie
FIN TANT QUE
```

Cet algorithme se termine, à condition qu’il existe effectivement un sommet : à chaque étape, nous choisissons la direction qui nous rapproche du sommet. Sur un plan infini sans aucune élévation, l’approche ne fonctionnerait toutefois pas.

Mais la description est imprécise : comment savons-nous quand nous avons atteint le sommet ? Et comment choisissons-nous la direction de la pente la plus forte ? Tourner dans chaque direction possible et vérifier la pente serait coûteux et lent.

Une alternative : dès que nous avons trouvé une direction avec une pente positive quelconque, nous continuons simplement à avancer et ne choisissons une nouvelle direction que lorsqu’on ne monte plus dans la direction actuelle. Au lieu de la recherche exhaustive, il suffit que la nouvelle direction soit *grossièrement* meilleure — nous l’acceptons même si elle n’est pas optimale. C’est ce qu’on appelle une **heuristique**. Nous pouvons choisir une nouvelle direction au hasard (*randomisation*) ou la dériver de la direction actuelle.

```text
TANT QUE une direction d avec une pente positive est disponible
    MARCHE n pas dans la direction choisie
    CHOISIS de façon heuristique une nouvelle direction d_h avec pente(d_h) > pente(d)
    d := d_h
FIN TANT QUE
```
