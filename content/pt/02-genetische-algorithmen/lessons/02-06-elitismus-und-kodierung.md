Na forma básica do algoritmo, o conjunto dos novos filhos passa a população da próxima geração — nesta forma, nenhuma solução da geração dos pais "sobrevive". Nos EA existe o conceito de **elitismo** (em inglês, *elitism*): a parte da geração dos pais com a fitness mais alta é transferida para a nova geração **sem alteração** (correspondentemente, menos filhos são gerados). Assim, garante-se que soluções já muito boas não se percam.

:::figure{src="elitismus.svg" alt="Elitismo: o indivíduo mais apto da geração parental passa para a próxima geração sem alterações"}
:::

:::note{title="Por que o elitismo é necessário"}
O elitismo é estritamente necessário para que o GA convirja com segurança para uma solução — caso contrário, ele se comporta mais como um "Random Walk".
:::

Os GAs aqui descritos usam uma **codificação direta**: o "genoma" codificado é também a solução em si. Na natureza, genes (genótipo) são convertidos de RNA em proteínas (fenótipo). Esse princípio também é conhecido nos GAs — por exemplo, na evolução de KNN, como será mostrado mais adiante no exemplo do [algoritmo NEAT](04-05-neat-grundlagen.html).
