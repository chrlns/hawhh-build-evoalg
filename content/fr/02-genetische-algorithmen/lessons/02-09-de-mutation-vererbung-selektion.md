Pour chaque génération, une étape de mutation est effectuée pour chaque individu. À partir de plusieurs individus de la génération actuelle, un vecteur muté `v` est généré. Storn et Price donnent dans leur article original sur le DE l’étape de mutation suivante :

```text
v_{i,G+1} = x_{r1,G} + F · (x_{r2,G} − x_{r3,G})
```

avec `v` comme individu muté et `r1, r2, r3 ∈ {1, 2, …, NP}` choisis au hasard avec `r1 ≠ r2 ≠ r3 ≠ i`.

`F ∈ (0, 2]` est un **facteur de pondération** (ou pas) qui détermine la part dans laquelle la différence des deux vecteurs `r2` et `r3` entre dans le vecteur muté — d’où aussi le nom *Differential* Evolution.

L’étape d’héritage utilise le vecteur muté `v` ainsi que l’individu actuel `x` pour générer un **vecteur test** (en anglais *trial vector*) `u`. Fondamentalement, on décide aléatoirement quels paramètres d’un individu sont conservés dans la génération suivante :

- Pour chaque paramètre `j`, un nombre aléatoire `r ∈ [0,1]` est choisi.
- Si `r ≤ CR`, le paramètre est repris du **mutant**, sinon de l’**individu d’origine**.
- `CR ∈ [0, 1]` est le *taux de croisement*, l’un des hyperparamètres de l’algorithme.
- De plus, on s’assure qu’au moins un paramètre provient du mutant (un indice `j` choisi au hasard est toujours repris de `v`).

L’étape de sélection décide quel individu est transmis à la génération suivante, en évaluant l’individu avec la fonction de coût :

```text
c_x := f(x_{i,G})        (coût de l’individu actuel)
c_u := f(u_{i,G+1})      (coût du vecteur test)
```

Si `c_u < c_x`, le nouvel individu `u` est transmis à la génération suivante ; sinon, `x` est conservé. On garantit ainsi que **DE converge vers une solution** (contrairement au GA classique sans élitisme).