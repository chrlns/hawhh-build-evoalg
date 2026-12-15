O algoritmo genético básico pode ser escrito como pseudocódigo (segundo Simon, *Evolutionary Optimization Algorithms*):

```text
Necessita: taxa de mutação p_m
População := {NP indivíduos aleatórios x_i}
ENQUANTO critério de parada não atendido
    Determine a fitness f(x_i) de cada indivíduo na população
    Filhos := {}
    ENQUANTO |Filhos| < |População|
        Escolha o par (x_j, x_k) da População para reprodução
        Gere os filhos v1, v2 a partir de x_j, x_k
        Filhos := Filhos ∪ {(v1, v2)}
    FIM ENQUANTO
    Mutação aleatória dos Filhos com probabilidade p_m
    População := Filhos
FIM ENQUANTO
```

O algoritmo apresentado é genérico em relação às muitas operações utilizadas — a seguir, tratamos das decisões individuais.