Para cada geração, é executado um passo de mutação para cada indivíduo. A partir de vários indivíduos da geração atual, é gerado um vetor mutado `v`. Storn e Price indicam em seu artigo original sobre DE o seguinte passo de mutação:

```text
v_{i,G+1} = x_{r1,G} + F · (x_{r2,G} − x_{r3,G})
```

com `v` como indivíduo mutado e `r1, r2, r3 ∈ {1, 2, …, NP}` escolhidos aleatoriamente, com `r1 ≠ r2 ≠ r3 ≠ i`.

`F ∈ (0, 2]` é um **fator de ponderação** (ou tamanho do passo), que determina com qual parcela a diferença dos dois vetores `r2` e `r3` entra no vetor mutado — daí também o nome *Differential* Evolution.

No passo de herança, o vetor mutado `v` é usado junto com o indivíduo atual `x` para gerar um **vetor de teste** (em inglês, *trial vector*) `u`. Basicamente, decide-se aleatoriamente quais parâmetros de um indivíduo são mantidos na próxima geração:

- Para cada parâmetro `j`, é escolhido um número aleatório `r ∈ [0,1]`.
- Se `r ≤ CR`, o parâmetro é escolhido da **mutante**; caso contrário, do **indivíduo original**.
- `CR ∈ [0, 1]` é a *Crossover Rate*, um dos hiperparâmetros do algoritmo.
- Adicionalmente, garante-se que ao menos um parâmetro provenha da mutante (um índice `j` escolhido aleatoriamente é sempre assumido de `v`).

O passo de seleção decide qual indivíduo é passado para a próxima geração, avaliando-o pela função de custo:

```text
c_x := f(x_{i,G})        (custo do indivíduo atual)
c_u := f(u_{i,G+1})      (custo do vetor de teste)
```

Se `c_u < c_x`, o novo indivíduo `u` é passado para a próxima geração; caso contrário, `x` permanece. Está assim assegurado que **o DE converge para uma solução** (ao contrário do GA clássico sem elitismo).