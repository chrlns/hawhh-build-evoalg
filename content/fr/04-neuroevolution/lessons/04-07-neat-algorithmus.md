```text
Population := {NP individus aléatoires, uniquement les nœuds d’entrée et de sortie}
TANT QUE critère d’arrêt non atteint
    Déterminer la fitness de chaque individu de la population
    Retirer les individus dont la fitness = 0
    Diviser la population en espèces
    Sélectionner les meilleurs individus comme élite
    Produire des descendants
    Mutation : ajouter aléatoirement des gènes de neurones ou de connexions
FIN TANT QUE
```

En détail :

- À partir de chaque individu (génotype) on génère un RNA évaluable, qui est évalué sur l’ensemble de données de test. Si la fitness est minimale (fitness = 0), l’individu est retiré.
- La population est divisée en différentes espèces à l’aide d’une mesure de distance et d’un seuil. Au début, toute la population appartient à une seule espèce et se diversifie au fil de l’algorithme.
- Les meilleurs individus d’une espèce sont protégés comme élite pour la génération suivante.
- Au sein de chaque espèce, des descendants sont produits — le concept d’espèces garantit que seuls des **individus compatibles sont rekombinés**.
- À la fin, des gènes de neurones ou de connexions sont insérés aléatoirement dans les génomes. Les RNA générés temporairement sont rejetés ; seul le génotype survit au terme d’une génération.

:::note{title="État d’avancement du script"}
Les sections « Indirect Encodings » (p. ex. Cellular Encoding, HyperNEAT, embryogenèse basée sur des L-systèmes) sont actuellement encore de simples espaces réservés dans le script de référence.
:::