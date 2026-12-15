## Uma execução não basta!

Se dois algoritmos forem comparados com base em execuções individuais (por exemplo, os custos do melhor indivíduo por geração), a afirmação **não é correta** — por causa da natureza estocástica dos EA, cada execução é diferente.

**Simulação Monte Carlo**: o experimento é repetido *n* vezes com **novos números aleatórios**. Só então os algoritmos podem ser comparados de forma sensata.

## Métricas de comparação

Das *n* repetições podem ser determinados, entre outros:

- **Média aritmética**
- **Variância**
- **Best Case**
- **Worst Case**

## Taxa de sucesso (Success Rate)

A taxa de sucesso mede a porcentagem de simulações bem-sucedidas, nas quais um valor abaixo de um **valor de limiar** é encontrado.

- A escolha (arbitrária) do valor de limiar e do número de execuções **influencia** a taxa de sucesso.
- É necessário um número irrealisticamente grande de execuções para se obter uma estimativa confiável.
- A taxa de sucesso sozinha **não fornece poder de afirmação suficiente** e deve ser complementada com outras métricas.

## Números aleatórios

- A compreensão dos geradores de números aleatórios é decisiva para resultados de simulação de EA válidos.
- O gerador de números aleatórios influencia o desempenho do EA. Mas: a qualidade do gerador de números aleatórios **não correlaciona necessariamente** com a qualidade da solução do EA — isso depende do problema e do algoritmo.
- A maioria dos números aleatórios é **pseudoaleatória** e é gerada com algoritmos determinísticos. (São então os EA realmente algoritmos estocásticos?)