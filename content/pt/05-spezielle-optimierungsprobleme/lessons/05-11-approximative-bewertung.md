Até então, pressupunha-se que a função de fitness é definida de forma inequívoca. **Isso não precisa ser assim!** Avaliações aproximadas ocorrem ou se tornam necessárias quando:

- a função de fitness **tem ruído**,
- as soluções são **dependentes do tempo ou instáveis**,
- o **cálculo é trabalhoso demais**.

## Função de fitness ruidosa

Exemplo bancada de ensaio de motores: o consumo é determinado pelo peso do combustível antes/depois do teste; a análise de gases de escape (CO, CO₂) é mais trabalhosa. Frequente no processamento de **valores de medição** — cada sensor tem mais ou menos ruído (processos aleatórios).

Questão fundamental: o indivíduo é realmente tão bom/tão ruim, ou apenas por influências aleatórias?

**Solução**: o indivíduo é **avaliado várias vezes em momentos diferentes e o valor de fitness é promediado**.

## Soluções estáveis

Às vezes, é preferível uma solução subótima, mas mais **estável** (exemplo roteamento de carros: a rota um pouco mais longa em vez do trecho mais curto, propenso a congestionamentos). No algoritmo, é possível testar soluções estáveis com ruído artificial.

## Avaliações que levam tempo

A função de fitness é crítica para o desempenho de um EA — especialmente se ela for extremamente trabalhosa ou baseada em uma aplicação real. O que fazer?

- Usar EA que necessitem do **menor número possível de avaliações de fitness** (por exemplo, Estratégias Evolutivas).
- Usar um **cache** para indivíduos já avaliados.
- Usar um **modelo** que aproxime a função de fitness real (avaliação de fitness baseada em modelo: M(x) ≈ F(x), com atualização regular do modelo por avaliações reais).