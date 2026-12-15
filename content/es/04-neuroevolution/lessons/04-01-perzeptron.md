Las redes neuronales artificiales (ARN) están inspiradas en las redes neuronales biológicas, como las que se encuentran en el cerebro de los vertebrados. Las ARN — al igual que sus modelos biológicos — consisten en **neuronas** conectadas entre sí mediante **sinapsis**.

Una de las primeras modelizaciones simples de una neurona es el **perceptrón**, presentado a finales de la década de 1950 por Frank Rosenblatt. El perceptrón posee *n* entradas; cada conexión entrante está ponderada con un peso real `w_i`.

Un perceptrón calcula la suma ponderada `z` con `w` de sus *n* entradas `x`:

```text
z = Σ (i=1..n) w_i · x_i  =  wᵀ · x
```

La salida `h` del perceptrón es el resultado de aplicar la **función de activación** `f` a la suma ponderada:

```text
h = f(z)
```

:::figure{src="perzeptron.svg" alt="Perceptrón: suma ponderada de las entradas, enviada mediante la función de activación f"}
:::
