Les automates finis sont des modèles mathématiques abstraits qui jouent un rôle central, en particulier en informatique théorique. Ils constituent un concept fondamental de modélisation des processus, des algorithmes et du traitement de l'information — et, en programmation évolutionnaire, ils forment souvent le codage des individus à faire évoluer.

Un automate fini (en anglais *finite state machine*, FSM) est une structure formelle représentée par un 5-uplet :

```text
M = (Q, Σ, δ, q₀, F)
```

où :

- `Q` est un ensemble fini d'**états**.
- `Σ` est un ensemble fini de **symboles d'entrée** (l'alphabet d'entrée).
- `δ: Q × Σ → Q` est la **fonction de transition**, qui décrit le passage d'un état à un autre sur la base d'un symbole d'entrée.
- `q₀` est l'**état initial**, avec `q₀ ∈ Q`.
- `F` est l'ensemble des **états finaux**, avec `F ⊆ Q`.

Un FSM traite une séquence d'entrée symbole par symbole, en actualisant son état selon la fonction de transition. L'automate **accepte** l'entrée s'il se termine dans un état final après le traitement.