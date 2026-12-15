:::figure{src="hillclimbing-lokale-optima.svg" alt="Paisagem de aptidão com vários ótimos locais e um ótimo global: a subida da encosta fica presa no ótimo local"}
:::

```text
ENQUANTO o pico não for atingido
    ESCOLHA a direção com maior declive
    VÁ um passo na direção escolhida
FIM ENQUANTO
```

Este algoritmo chega ao fim, sob a condição de que realmente exista um pico: em cada passo, escolhemos a direção que nos aproxima mais do pico. Em uma superfície infinita sem nenhuma elevação, a abordagem não funcionaria.

A descrição, porém, é imprecisa: de onde sabemos quando chegamos ao pico? E como escolhemos a direção de maior declive? Girar em cada direção possível e verificar o declive seria trabalhoso e lento.

Uma alternativa: assim que encontrarmos uma direção com qualquer declive positivo, simplesmente continuamos caminhando e só escolhemos uma nova direção quando não for mais possível subir na direção atual. Em vez da busca exaustiva, basta que a nova direção seja *aproximadamente* melhor — aceitamos uma direção que não seja ótima. Isso é chamado de **heurística**. Uma nova direção pode ser escolhida aleatoriamente (*randomização*) ou derivada da direção atual.

```text
ENQUANTO existir uma direção d com declive positivo
    VÁ n passos na direção escolhida
    ESCOLHA heuristicamente uma nova direção d_h com declive(d_h) > declive(d)
    d := d_h
FIM ENQUANTO
```
