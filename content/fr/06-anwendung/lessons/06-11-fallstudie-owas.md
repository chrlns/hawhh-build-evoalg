## L’application

Objectif : **détecter les postures corporelles nocives** — captées par capteurs grâce à une **combinaison de motion capture inertielle**.

Pourquoi l’automatisation est-elle nécessaire ? L’observation manuelle est peu fiable :

- **OWAS** (Ovako Working Posture Analysing System) évalue une posture en **trois catégories : bras, dos, jambes**.
- Intervalle d’évaluation : toutes les **30 à 60 secondes**.
- La fiabilité inter-observateurs a été déterminée dans le cadre d’une étude préalable [Lins 2020]. Les valeurs de référence de [Diego-Maz and Alcaide-Marzal 2014] montrent de grandes fluctuations — par exemple pour les jambes, seulement 66 % à 98 % de concordance entre observateurs.

## Approche : modèle de classification avec NEAT

Au lieu de l’évaluation manuelle OWAS, c’est un **modèle de classification néo-évolutif** qui est entraîné : un réseau entraîné avec **NEAT** associe les données de la combinaison aux postures corporelles (voir [algorithme NEAT](04-07-neat-algorithmus.html)).

## Discussion

Les résultats de classification sont perfectibles. Raisons possibles :

- contradictions dans les données,
- trop peu de données,
- erreurs de la combinaison et erreurs de calibration,
- plis des vêtements.

Pistes d’amélioration :

- plus de données…,
- modéliser les contraintes du squelette,
- classifyurs binaires.

* Travail de licence (Bachelorarbeit) de Tobias Bossert, université d’Oldenburg.