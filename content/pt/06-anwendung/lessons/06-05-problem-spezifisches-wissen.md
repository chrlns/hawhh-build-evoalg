## Otimizador global, mas não cego

Os EA são **otimizadores globais** e não precisam de um modelo do problema. Ainda assim, pode ser vantajoso considerar **informações específicas do problema**, por exemplo:

- o tamanho do espaço de busca,
- restrições (compare [Restrições](05-01-randbedingungen.html)).

## Estratégias de busca local

Estratégias de busca locais podem melhorar o resultado:

- O **EA busca grosseiramente** (busca global).
- Um **algoritmo específico do problema (local) faz o ajuste fino**.

Use o conhecimento que você tem sobre o problema!