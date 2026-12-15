## Gestion de versions et archivage

Évidemment : utilisez une **gestion de versions** pour le code. Il est également utile de sauvegarder les **résultats** :

- Définissez un **schéma de nommage** pour les fichiers de résultats.
- Archivez les résultats (par exemple avec Git).
- Enregistrez les résultats **ensemble avec les paramètres** — y compris la **graine du RNG** !

## Points de contrôle (checkpoints)

Les algorithmes évolutionnaires sont coûteux en calcul. C’est pourquoi :

- Enregistrez les **résultats intermédiaires**.
- Permettez la **reprise à partir de points de contrôle** ou d’une population existante, au lieu de repartir de zéro à chaque fois.