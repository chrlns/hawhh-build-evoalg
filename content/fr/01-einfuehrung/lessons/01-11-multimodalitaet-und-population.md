:::note{title="Unimodal ? — La pratique est multimodale"}
Des fonctions très simples avec un seul extremum (unimodales) sont rares en pratique. La plupart du temps, nous voulons étudier des fonctions **multimodales** qui possèdent plusieurs extrema. Hill Climbing atteint ici ses limites : en raison de sa stratégie de recherche locale, il choisit par principe le minimum le plus proche.
:::

Figure : la fonction de Fletcher-Powell est un exemple de fonction de test multimodale avec de nombreux minima locaux.

![Fonction de Fletcher-Powell, représentation en trois dimensions avec de nombreux minima locaux](../assets/media/fletcher_powell.png)

Retour à l’image du grimpeur : supposons que le grimpeur ne soit pas seul en route, mais dans un groupe plus large. Idéalement, tous sautent en parachute, répartis uniformément sur l’ensemble de la chaîne de montagnes. Ensuite, chacun exécute de son côté l’algorithme du grimpeur, et ils atterrissent (s’il y a plusieurs montagnes) sur des sommets différents. À la fin, ils comparent seulement leurs valeurs d’altimètre.

Transposé aux algorithmes : nous ne partons pas d’un seul point de départ (aléatoire), mais de plusieurs points de départ, répartis si possible uniformément sur tout l’espace de recherche. Ces points dans l’espace de recherche sont appelés, en référence à la biologie, **individus** (ou plus mathématiquement : *candidats à solution*), et leur ensemble la **population**. Les EA combinent le principe fondamental de l’adaptation itérative de la solution avec l’idée de population — nous en dirons plus là-dessus dans les [principes fondamentaux](01-12-iterative-anpassung-und-population.html).