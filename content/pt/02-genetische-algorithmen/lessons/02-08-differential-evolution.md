O **algoritmo de Differential Evolution** (DE) é um algoritmo genético de otimização genérico, que trabalha especialmente bem com **funções de custo não lineares e não diferenciáveis**.

Como a maioria dos algoritmos evolutivos, o DE é baseado em população e otimiza os indivíduos de dimensão *D* da população ao longo de várias gerações:

```text
x_{i,G}   com  i = 1..NP,  G = 1..G_max
```

Assim, em cada geração, *NP* indivíduos são otimizados ao longo de até *G_max* gerações. O DE também consiste nos passos individuais de **mutação, herança e seleção**, em que os passos individuais apresentam diferenças claras em relação ao GA clássico.

```text
Necessita: F ∈ (0, 2]     (fator de ponderação / tamanho do passo)
Necessita: CR ∈ (0, 1]    (Crossover Rate)
População := {NP indivíduos aleatórios x_i}
ENQUANTO critério de parada não atendido
    PARA cada x_i
        Mutação de x_i com F e x_r1, x_r2, x_r3 escolhidos aleatoriamente, gerando v_i
        Gere o vetor de teste u_i a partir de v_i com CR
        SE f(u_i) < f(x_i)
            x_i := u_i
        FIM SE
    FIM PARA
FIM ENQUANTO
```