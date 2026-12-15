## EA são algoritmos estocásticos

Algoritmos evolutivos dependem de números aleatórios — **cada execução é diferente**.

- Mesmo com uma probabilidade de sucesso pequena (mas maior que 0), algo assim é possível: 10 fracassos seguidos e, na 11ª tentativa, sucesso!
- **Controle o acaso!**

## Seed fixo na depuração

Ao depurar o código, você deve definir um **seed fixo** para o gerador de números aleatórios (RNG).

- Com seed fixo, cada execução repete exatamente o mesmo desenvolvimento.
- Assim, você pode distinguir se maus resultados provêm do algoritmo ou do azar nos números aleatórios.

:::note{title="Atenção"}
Resultados obtidos com uma única execução (aleatória) são quase sem valor — compare sempre várias execuções (veja [Simulação Monte Carlo](06-10-monte-carlo-simulation.html)).
:::