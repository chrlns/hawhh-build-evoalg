## Dominance de Pareto

Un individu B **domine** un individu A s’il est meilleur que A pour au moins une fonction d’évaluation et n’est pas moins bon pour les autres.

Formellement :

```text
B >dom A  ⟺  pour tout 1 ≤ i ≤ k : F_i(B.G) ≥ F_i(A.G)
           et  il existe un 1 ≤ i ≤ k : F_i(B.G) > F_i(A.G)
```

## Front de Pareto

Réciproquement, nous formulons l’ensemble des **candidats-solutions non dominés** :

```text
nondom(P) := { A ∈ P | pour tout B ∈ P : non (B >dom A) }
```

- *nondom(Ω)* est ce que nous appelons le **front de Pareto**.
- L’optimisation multiobjectif signifie : trouver un candidat-solution « raisonnable » **sur le front de Pareto**.