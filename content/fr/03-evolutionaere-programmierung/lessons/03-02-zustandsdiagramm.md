Pour représenter visuellement un FSM, on utilise souvent un **diagramme d'états** : chaque état est représenté par un cercle, les transitions par des flèches. L'état initial est signalé par une flèche partant d'un cercle vide, les états finaux par des cercles doubles.

Exemple : un automate avec les états q₁ (initial), q₂ et q₃ (état final) sur l'alphabet {0, 1} :

- Dans q₁ : à la lecture de `0`, l'automate reste en q₁ (boucle sur lui-même) ; à `1`, il passe en q₂.
- Dans q₂ : à `1`, il reste en q₂ ; à `0`, il passe en q₃.
- Dans q₃ : à `0` ou `1`, il revient en q₂.

La séquence d'entrée `101` mène ainsi de q₁ via q₂ → q₃ → q₂ et **n'est pas** acceptée par cet automate (q₂ n'est pas un état final), tandis que la séquence `10` se termine en q₃ et est acceptée.