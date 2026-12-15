La nature produit (involontairement) parfois des erreurs lors de la copie du code génétique : l’ADN n’est pas copié parfaitement, la copie contient parfois de petites erreurs — les fameuses **mutations**. Les mutations peuvent affecter l’organisme, de façon positive comme négative :

- Les mutations négatives se développent défavorablement par rapport aux variantes non mutées (par exemple au niveau de la capacité de reproduction ou du camouflage).
- Les mutations positives créent un avantage de survie et se propagent. Les bactéries réussissent ainsi, par exemple, relativement vite à s’adapter aux antibiotiques : seules les bactéries porteuses d’une mutation avantageuse survivent au traitement et sont résistantes.

En nature, une **sélection implicite** a lieu par le biais de la survie ; cette sélection constitue le point de départ de la génération suivante.

Les EA utilisent la mutation comme étape importante pour apporter de la **variation** dans la population : de petits changements aléatoires de dimensions individuelles d’une solution possible apportent l’heuristique dans les EA. En revanche, chez les EA, la sélection se fait de façon **explicite** : par l’évaluation des individus par la fonction objectif, l’EA peut décider quels candidats à solution éliminer et lesquels reprendre dans la génération suivante. Cependant, la survie des meilleurs candidats n’est pas obligatoire — les EA peuvent aussi atteindre leur but uniquement par rekombination et transmission héréditaire.

En nature, les organismes qui réussissent parviennent à s’accoupler (dans le cas de la reproduction sexuelle) ou à survivre jusqu’à ce qu’ils puissent produire une descendance (par exemple les bactéries). Le code génétique des parents est alors conservé ou **combiné**, afin de produire un génome adapté pour la descendance.

Les EA utilisent aussi ce principe. L’idée : les individus qui sont déjà assez proches de la solution recherchée (sur la base du résultat de la fonction de fitness) peuvent être **combinés** pour se rapprocher encore davantage de l’optimum.