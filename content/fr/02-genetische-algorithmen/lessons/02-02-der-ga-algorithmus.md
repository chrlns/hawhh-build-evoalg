L’algorithme génétique de base peut s’écrire sous forme de pseudocode (d’après Simon, *Evolutionary Optimization Algorithms*) :

```text
Nécessite : taux de mutation p_m
Population := {NP individus aléatoires x_i}
TANT QUE critère d’arrêt non satisfait
    Déterminer la fitness f(x_i) de chaque individu de la population
    Enfants := {}
    TANT QUE |Enfants| < |Population|
        Choisir un couple (x_j, x_k) dans la population pour la reproduction
        Générer les enfants v1, v2 à partir de x_j et x_k
        Enfants := Enfants ∪ {(v1, v2)}
    FIN TANT QUE
    Muter aléatoirement les enfants avec la probabilité p_m
    Population := Enfants
FIN TANT QUE
```

:::figure{src="ga-ablauf.svg" alt="Déroulement de l'algorithme génétique : initialiser la population, évaluer l'aptitude, sélectionner, recombiner, muter — jusqu'au critère d'arrêt"}
:::

L’algorithme présenté laisse indéterminées de nombreuses opérations utilisées — dans la suite, nous détaillerons chacune de ces décisions.
