As redes neurais artificiais (RNA) são inspiradas nas redes neurais biológicas, como as encontradas no cérebro dos vertebrados. As RNA — assim como seus modelos biológicos — consistem em **neurônios**, que estão conectados entre si por **sinapses**.

Para uma primeira modelagem simples de um neurônio, pertence ao final da década de 1950 o **perceptron**, apresentado por Frank Rosenblatt. O perceptron possui *n* entradas; cada conexão de entrada é ponderada por um peso real `w_i`.

Um perceptron calcula a soma ponderada por `w` de suas *n* entradas `x`:

```text
z = Σ (i=1..n) w_i · x_i  =  wᵀ · x
```

A saída `h` do perceptron é o resultado da aplicação da **função de ativação** `f` sobre a soma ponderada:

```text
h = f(z)
```

:::figure{src="perzeptron.svg" alt="Perceptron: soma ponderada das entradas, encaminhada pela função de ativação f"}
:::
