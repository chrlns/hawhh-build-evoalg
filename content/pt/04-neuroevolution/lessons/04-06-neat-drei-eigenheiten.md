### 1. Topologia mínima (complexificação)

O NEAT inicializa a população inicialmente com a menor complexidade possível: as RNA têm no início apenas uma camada de entrada e uma camada de saída, cujo número de neurônios é definido pelo caso de aplicação. O algoritmo **adiciona novos neurônios e conexões em seu passo de mutação**, de modo que, a cada geração, surgem indivíduos mais complexos e diferentes. Esse princípio é chamado de **complexificação** (em inglês, *complexification*).

### 2. Rastreamento de mudanças de topologia (Innovation Numbers)

Quando topologias diferentes — ou seja, números diferentes de conexões e neurônios — são evoluídas, surge a questão de como seções genéticas pertencentes juntas podem ser combinadas em um vetor unidimensional. O NEAT resolve o problema com uma **Innovation Number** global, que é atribuída a cada gene recém-adicionado. O número também é **herdado**, de modo que, nos descendentes, genes coincidentes possam ser encontrados para a fusão (crossover). O número de genes coincidentes determina também a semelhança entre os indivíduos.

### 3. Espécies

Quando RNA mutam no NEAT e sua complexidade aumenta, é provável que a fitness **primeiro diminua**, antes de os pesos serem treinados para a nova topologia. Para que indivíduos mutados não sejam expulsos por concorrentes mais simples devido à sua fraqueza inicial, o NEAT introduce o conceito de **espécies**:

- Indivíduos que se assemelham muito (genoma muito semelhante) são reunidos em uma espécie.
- Herança e seleção ocorrem apenas **dentro de uma espécie**.
- Assim, garante-se que indivíduos topologicamente diferentes não se expulsam mutuamente, mas apenas exemplares mais fracos da própria espécie.

Com esse conceito, a **coco-evolução** é possível no NEAT: a otimização paralela de diferentes abordagens de solução ao longo de muitas gerações.