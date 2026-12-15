As **restrições** (em inglês, *constraints*) limitam adicionalmente a área das soluções possíveis. Elas são um critério adicional, além da função de avaliação `f`, pelo qual os candidatos a solução são julgados.

Para um espaço de busca Ω dado, uma restrição é ao menos uma função da forma:

```text
rand: Ω → {true, false}
```

Por que "ao menos"? Porque também pode haver funções de restrição que indicam *quão fortemente* a restrição foi violada.

## Restrições rígidas e flexíveis

- **Restrição rígida**: deve obrigatoriamente ser cumprida → indivíduos que não a cumprem são frequentemente **inválidos**.
- **Restrição flexível**: deve ser cumprida → indivíduos que não a cumprem ainda são **válidos**.

## Exemplo: empresa industrial

Um plano de ocupação de máquinas deve ser otimizado — o que produz qual máquina quando?

- *Restrição rígida*: a sequência deve ser cumprida, por exemplo, primeiro furar os furos para parafusos e só depois montar os parafusos.
- *Restrição flexível*: o tempo ocioso de cada máquina deve ser inferior a 10 minutos.