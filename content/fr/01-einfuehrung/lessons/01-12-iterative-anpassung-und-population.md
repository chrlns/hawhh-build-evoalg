Comme on a pu le voir avec [l’algorithme du grimpeur](01-07-bergsteiger-metapher.html), la recherche de la cible se déroule en petits pas indépendants. Après chaque pas, on vérifie au besoin si nous sommes toujours sur la bonne voie, et on adapte éventuellement la direction. Nous appelons cette procédure pas à pas **itérative**.

Ce principe se retrouve aussi en biologie : l’être vivant parfait n’apparaît pas soudainement, mais c’est par de petits ajustements à chaque nouvelle génération (c’est-à-dire à chaque étape d’itération) que l’adaptation à un environnement changeant réussit.

:::note{title="Exemple actuel"}
Comme nous, les humains, modifions tellement la planète par nos influences industrielles, il peut arriver dans certains écosystèmes que les êtres vivants ne parviennent plus à s’adapter par de petits ajustements aux changements disruptifs. La conséquence : des espèces entières et avec elles des écosystèmes entiers disparaissent.
:::

Tout comme en nature des populations d’êtres vivants rivalisent, les EA utilisent également plusieurs candidats à solution en même temps. Nous utilisons en règle générale un ensemble de candidats à solution (appelé **population**) qui s’optimise au fil des itérations de l’algorithme.