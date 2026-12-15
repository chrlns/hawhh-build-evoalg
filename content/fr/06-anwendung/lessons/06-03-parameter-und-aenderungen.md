## Petite modification, grand effet

De minimalistes ajustements des paramètres **peuvent avoir un grand effet** sur les résultats !

En cas de bons résultats, il est important de :

- **Noter tous les paramètres**, aussi peu importants qu’ils puissent sembler.
- **Noter la graine aléatoire (random seed)**, afin que le résultat puisse être reproduit.

## Grande modification, faible effet

Il arrive que vous modifiiez considérablement quelque chose dans l’algorithme ou les paramètres :

- Si le résultat s’améliore : tant mieux !
- Si le résultat reste **inchangé** : c’est un **indice d’un problème fondamental** :
  - L’algorithme évolutionnaire est peut-être inadapté à la résolution du problème.
  - Le problème n’a pas encore été formulé de manière suffisamment précise (en particulier la **fonction de fitness**).
- Remède : **test systématique des paramètres**.