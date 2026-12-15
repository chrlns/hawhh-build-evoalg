A abordagem ingênua — otimizar as funções objetivo individualmente, uma após a outra — frequentemente não faz sentido. Abordagens típicas:

## Modificação da função de avaliação (métodos agregadores)

- Decisão sobre a importância das funções objetivo individuais por meio de **fatores de ponderação η_i**.
- Exemplo **combinação linear**: `f(x) = Σ f_i(x) · η_i`
- Desvantagem: os fatores de ponderação são difíceis de ajustar, pois não conhecemos previamente o curso da fronteira de Pareto.

## Método min-max

Ideia: concentração na função objetivo que possui atualmente o **maior valor de função** (mais distante de um mínimo):

```text
f(x) = máx sobre i de f_i(x)
```

Para a normalização com fatores de ponderação e valor-alvo y_i*:

```text
f(x) = máx sobre i de η_i · |f_i(x) − y_i*|
```

## Geração próximo à fronteira de Pareto

- Abordagem simples: otimização múltipla com funções objetivo ponderadas de forma diferente, por exemplo, `f(x) = η · f₁(x) + (1 − η) · f₂(x)`.
- Desvantagem: funciona bem apenas para a forma **convexa** da fronteira de Pareto (convexa = curvada para fora).
- Melhoria: o **algoritmo VEGA** (*Vector Evaluated Genetic Algorithm*): seleção baseada em fitness, mas em cada caso apenas sobre **uma** função de fitness — para cada um dos k critérios, k indivíduos são escolhidos conforme a função correspondente; depois, os operadores genéticos usuais são aplicados. Desvantagem: a seleção favorece pontos extremos.