## Optimiseur global, mais pas à l’aveugle

Les algorithmes évolutionnaires sont des **optimiseurs globaux** et n’ont pas besoin d’un modèle du problème. Il peut néanmoins être avantageux de tenir compte d’**informations spécifiques au problème**, par exemple :

- la taille de l’espace de recherche,
- les conditions aux limites (voir [conditions aux limites](05-01-randbedingungen.html)).

## Stratégies de recherche locale

Des stratégies de recherche locale peuvent améliorer le résultat :

- L’**algorithme évolutionnaire effectue une recherche grossière** (recherche globale).
- Un **algorithme spécifique au problème (local) effectue le réglage fin**.

Exploitez les connaissances que vous possédez sur le problème !