L’**algorithme d’évolution différentielle** (DE) est un algorithme génétique d’optimisation générique qui fonctionne particulièrement bien avec les **fonctions de coût non linéaires et non dérivables**.

Comme la plupart des algorithmes évolutionnaires, DE est basé sur les populations et optimise les individus *D*-dimensionnels de la population sur plusieurs générations :

```text
x_{i,G}   avec  i = 1..NP,  G = 1..G_max
```

Ainsi, à chaque génération, *NP* individus sont optimisés sur jusqu’à *G_max* générations. DE se compose lui aussi des étapes individuelles **mutation, héritage et sélection**, les différentes étapes présentant des différences marquées par rapport au GA classique.

```text
Nécessite : F ∈ (0, 2]     (facteur de pondération / pas)
Nécessite : CR ∈ (0, 1]    (taux de croisement)
Population := {NP individus aléatoires x_i}
TANT QUE critère d’arrêt non satisfait
    POUR chaque x_i
        Muter x_i avec F et des x_r1, x_r2, x_r3 choisis au hasard en v_i
        Générer un vecteur test u_i à partir de v_i avec CR
        SI f(u_i) < f(x_i)
            x_i := u_i
        FIN SI
    FIN POUR
FIN TANT QUE
```