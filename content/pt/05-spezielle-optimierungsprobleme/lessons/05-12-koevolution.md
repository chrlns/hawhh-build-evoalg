## Avaliação por casos de teste

Para muitos problemas, não pode ser determinada de todo uma função de avaliação universalmente válida.

Exemplo: para uma cidade, os intervalos dos semáforos devem ser ajustados de modo que, em todas as situações de trânsito, os tempos de espera sejam pequenos. Estão disponíveis dados de várias situações de trânsito, com base nas quais vários ciclos são simulados.

- Abordagem intuitiva: limitamo-nos a **casos de teste**.
- Problema: o EA otimiza em relação aos casos de teste → **nenhuma generalização!**

## Algoritmo coevolutivo

- População P^(L) de **candidatos a solução** e população P^(T) de **casos de teste**.
- A cada teste, um indivíduo é avaliado em relação a um caso de teste.
- Seja x ∈ [0, 1] a avaliação de um indivíduo em relação a um teste — então **1 − x é a avaliação do teste**.
- As últimas v avaliações são armazenadas no indivíduo e no caso de teste → **formação de média**.
- Seleção baseada em fitness do indivíduo e do teste.

Assim surgem pressão mútua e adaptação em ambos os lados — um padrão típico em processos evolutivos práticos.