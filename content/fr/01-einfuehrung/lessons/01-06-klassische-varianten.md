Depuis le développement (ou mieux : la découverte) des premiers EA dans les années 1960, quatre variantes fondamentales se sont cristallisées — les algorithmes évolutionnaires classiques :

| Variante | Anglais | Chapitre |
| --- | --- | --- |
| Algorithmes génétiques (AG) | genetic algorithms | [Chapitre 2](02-02-der-ga-algorithmus.html) |
| Programmation évolutionnaire (PE) | evolutionary programming | [Chapitre 3](03-01-definition-eines-endlichen-automaten.html) |
| Stratégies évolutionnaires (SE) | evolutionary strategies | (à venir) |
| Programmation génétique (PG) | genetic programming | (à venir) |

Sur cette base, il existe d’autres variantes plus complexes, par exemple **Differential Evolution** (voir [Section 2.2](02-08-differential-evolution.html)), **Ant Colony Optimization** et **Particle Swarm Optimization**. Il existe en plus des EA pour la création de topologies et pour l’entraînement de réseaux de neurones artificiels — la *neuroévolution* (voir [Chapitre 4](04-01-perzeptron.html)).

:::note{title="Termes"}
Le terme *algorithmes évolutionnaires* est utilisé ici comme catégorie englobante. Un synonyme parfois utilisé (surtout en anglais) est *Evolutionary Computation* (EC). EC et EA sont un sous-domaine essentiel de la *Computational Intelligence* (CI) et de l’intelligence artificielle (IA).
:::

Les premiers EA ont été conçus pour étudier les processus d’adaptation biologique ou pour créer une intelligence artificielle par évolution simulée. Mais il est vite devenu clair que les EA conviennent aussi à la résolution de **problèmes d’optimisation**. Typique est l’optimisation, ou la détermination approximative, de fonctions ou de paramètres de fonction ; on parle alors d’*EA d’optimisation*.