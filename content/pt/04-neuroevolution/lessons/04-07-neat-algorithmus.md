```text
População := {NP indivíduos aleatórios, apenas nós de entrada e saída}
ENQUANTO critério de parada não atendido
    Determine a fitness de cada indivíduo na população
    Remova indivíduos com fitness = 0
    Divida a população em espécies
    Escolha os melhores indivíduos como elite
    Gere descendentes
    Mutação: adicione aleatoriamente genes de neurônio ou genes de conexão
FIM ENQUANTO
```

Em detalhes:

- De cada indivíduo (genótipo) é gerada uma RNA avaliável e esta é avaliada contra o conjunto de dados de teste. Se a fitness for mínima (fitness = 0), o indivíduo é removido.
- A população é dividida em diferentes espécies com base em uma medida de distância e um valor de limiar. No início, toda a população pertence a uma única espécie e se diversifica ao longo do algoritmo.
- Os melhores indivíduos de uma espécie são protegidos como elite para a próxima geração.
- Dentro de cada espécie, descendentes são gerados — o conceito de espécies garante que apenas **indivíduos compatíveis sejam recombinados**.
- No final, genes de neurônio ou de conexão são inseridos nos genomas de forma aleatória. As RNA geradas temporariamente são descartadas; apenas o genótipo permanece ao longo de um ciclo de geração.

:::note{title="Situação do roteiro"}
As seções "Indirect Encodings" (por exemplo, Cellular Encoding, HyperNEAT, embriogenia baseada em L-Systems) são atualmente ainda espaços reservados no roteiro modelo.
:::