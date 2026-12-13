L’évaluation de la fonction de fitness a une influence essentielle sur les performances d’un GA — elle constitue la partie spécifique à l’application de l’algorithme. La fonction évalue la pertinence d’un candidat-solution et renvoie une valeur de fitness :

- Si le problème est formulé comme un **problème de minimisation**, on parle de **fonction de coût**.
- En cas de **maximisation**, on parle de **fonction de fitness**.

Les deux sont des *fonctions objectif* (en anglais *objective function*) :

```text
min_x f(x)  ⇒  f est une fonction de coût ou une fonction objectif
max_x f(x)  ⇒  f est une fonction de fitness ou une fonction objectif
```