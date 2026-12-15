## A aplicação

Objetivo: **detectar posturas corporais nocivas** — captadas sensorialmente com um **traje inertial de motion capture**.

Por que a automatização é necessária? A observação manual é pouco confiável:

- O **OWAS** (Ovako Working Posture Analysing System) avalia uma postura corporal em **três categorias: braços, tronco, pernas**.
- Intervalo de avaliação: a cada **30–60 segundos**.
- A confiabilidade entre observadores foi determinada no âmbito de um estudo preliminar [Lins 2020]. Valores de comparação de [Diego-Maz and Alcaide-Marzal 2014] mostram grandes flutuações — por exemplo, nas pernas apenas 66 % a 98 % de concordância entre os observadores.

## Abordagem: modelo de classificação com NEAT

Em vez da avaliação manual do OWAS, um **modelo de classificação neuroevolutivo** é treinado: uma rede treinada com **NEAT** atribui os dados do traje a posturas corporais (compare [algoritmo NEAT](04-07-neat-algorithmus.html)).

## Discussão

Os resultados da classificação são passíveis de melhoria. Possíveis razões:

- contradições nos dados,
- dados insuficientes,
- erros do traje e erros de calibração,
- caimento das dobras da roupa.

Abordagens para melhoria:

- mais dados …
- modelar restrições no esqueleto,
- classificadores binários.

* Trabalho de conclusão de curso de Tobias Bossert, Uni Oldenburg.