Dans la forme de base de l’algorithme, l’ensemble des nouveaux enfants constitue la population de la génération suivante — sous cette forme, aucune solution de la génération parente ne « survit ». Dans les algorithmes évolutionnaires existe le concept d’**élitisme** (en anglais *elitism*) : la partie de la génération parente ayant la fitness la plus élevée est reprise dans la nouvelle génération **sans modification** (en conséquence, moins d’enfants sont générés). On garantit ainsi que d’excellentes solutions déjà trouvées ne se perdent pas.

:::figure{src="elitismus.svg" alt="Élitisme : l'individu le plus apte de la génération parentale passe à la génération suivante sans modification"}
:::

:::note{title="Pourquoi l’élitisme est nécessaire"}
L’élitisme est indispensable pour que le GA converge sûrement vers une solution — sinon, il se comporte plutôt comme une marche aléatoire (« Random Walk »).
:::

Les GA décrits ici utilisent un **codage direct** : le « génome » codé est aussi la solution elle-même. Dans la nature, les gènes (génotype) sont traduits de l’ARN en protéines (phénotype). Ce principe est également connu dans les GA — par exemple lors de l’évolution de k-NN, comme le montrera plus tard l’exemple de l’[algorithme NEAT](04-05-neat-grundlagen.html).
