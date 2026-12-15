## Abordagem de decodificador

Na abordagem de decodificador, otimiza-se sobre um **novo genótipo**; a decodificação do genótipo gera exclusivamente soluções válidas no espaço de busca original.

:::note{title="Pré-requisito: conhecibilidade"}
A propriedade *conhecibilidade* é obrigatória — as restrições devem estar presentes como fórmula matemática.
:::

Exemplo para Ω = [0, 6] × [0, 4] com a decodificação:

```text
dec(x, y) = (x, y)                                   se y < 1
dec(x, y) = (4/3 · (y − 1) + (7 − y)/6 · x,  y)      se y ≥ 1
```

## Funções de penalidade

Ideia: **punição de indivíduos inválidos** na função de fitness.

Se a função de fitness não for executável para indivíduos inválidos, então:

```text
f̃(x) = f(x)            se x válido
f̃(x) = f'(x)           se x inválido
```

Caso contrário (fitness calculável):

```text
f̃(x) = f(x)            se x válido
f̃(x) = f(x) + Straf(x) se x inválido
```

É importante que um indivíduo inválido, apesar da punição, seja avaliado pior do que qualquer indivíduo válido: para todo x inválido e todo y válido, vale `f̃(x) < max f̃(y)`, ou seja, `f̃(y) é superior a todo x inválido`.