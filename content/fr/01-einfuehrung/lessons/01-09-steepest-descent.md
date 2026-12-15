Laissons l’image du grimpeur de côté et formulons l’algorithme de manière générale. Soit `f` une fonction **unimodale** avec `f: ℝⁿ → ℝ`, pour laquelle on cherche un `x` tel que `f(x)` devienne minimale. Nous formulons le problème comme un problème de minimisation : min<sub>x</sub> `f(x)` — pour être concret, nous ne cherchons pas le sommet, mais la vallée la plus basse.

La variante *steepest descent hill climbing* fait dans chaque dimension un petit pas aléatoire dans la plage ±ε et choisit la direction de la descente la plus raide :

```text
x₀ := x ∈ ℝⁿ
ε    := petite taille de pas
TANT QUE condition d’arrêt pas atteinte
    POUR q in [1, n]           // petit pas dans chaque direction
        ξ ~ U(−ε, ε)          // petite taille de pas aléatoire
        x_q := x₀
        x_q[q] := x_q[q] + ξ
    FIN POUR
    x* := ARGMIN sur tous les x_q de f(x_q)   // descente la plus raide
    SI f(x*) < f(x₀)
        x₀ := x*               // direction de descente trouvée
    SINON
        Arrêt : minimum (local) atteint
        x₀ pourrait être réinitialisé au hasard pour continuer ailleurs
    FIN SI
FIN TANT QUE
```

L’heuristique réside dans le choix de la **taille de pas** ε : des pas très petits atteignent le minimum avec plus de précision, mais nécessitent beaucoup d’itérations. Des pas trop grands sautent peut-être au-delà de la cible, mais arrivent plus vite à proximité du minimum. De nombreuses améliorations sont possibles, par exemple un ajustement dynamique de la taille de pas ou la sélection aléatoire de dimensions individuelles.