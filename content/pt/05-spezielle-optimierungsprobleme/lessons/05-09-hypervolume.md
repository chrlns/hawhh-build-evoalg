Quão boa é uma aproximação da fronteira de Pareto? Um critério para isso é o **Hypervolume**.

Dados m pontos da fronteira de Pareto aproximada P_f com valores de função de k dimensões f(x_j). Então vale:

```text
S(P_f) = Σ (j=1..m)  Π (i=1..k)  f_i(x_j)
```

Em um problema de minimização: **quanto menor o hypervolume, melhor** a aproximação da fronteira de Pareto.

Exemplo: P_f = {[1, 5], [2, 3], [5, 1]} → 1·5 + 2·3 + 5·1 = 5 + 6 + 5 = **16**.

## Melhorias

- Problema: e se m = 0? Mais pontos = pior?
- Melhoria 1: **normalizar o hypervolume com o número de pontos**.
- Melhoria 2: determinar o hypervolume em relação a outro **ponto de referência r** — em problemas de minimização, o hypervolume é então **maximizado**.