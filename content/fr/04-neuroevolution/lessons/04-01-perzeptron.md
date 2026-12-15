Les réseaux de neurones artificiels (RNA) sont inspirés des réseaux neuronaux biologiques tels qu’on les trouve dans le cerveau des vertébrés. Les RNA — comme leurs modèles biologiques — sont constitués de **neurones** reliés entre eux par des **synapses**.

Une première modélisation simple d’un neurone est le **perceptron**, présenté à la fin des années 1950 par Frank Rosenblatt. Le perceptron possède *n* entrées ; chaque connexion entrante est pondérée par un poids réel `w_i`.

Un perceptron calcule la somme `z` de ses *n* entrées `x`, pondérée par `w` :

```text
z = Σ (i=1..n) w_i · x_i  =  wᵀ · x
```

La sortie `h` du perceptron est le résultat de l’application de la **fonction d’activation** `f` à la somme pondérée :

```text
h = f(z)
```

:::figure{src="perzeptron.svg" alt="Perceptron : somme pondérée des entrées, transmise par la fonction d'activation f"}
:::
