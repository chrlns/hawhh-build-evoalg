A avaliação da função de fitness tem influência essencial no desempenho de um GA — ela é a parte específica da aplicação do algoritmo. A função avalia a utilidade de um candidato a solução e retorna um valor de fitness:

- Se o problema for formulado como **problema de minimização**, fala-se em **função de custo**.
- Na **maximização**, fala-se em **função de fitness**.

Ambas são *funções objetivo* (em inglês, *objective function*):

```text
min_x f(x)  ⇒  f é função de custo ou função objetivo
max_x f(x)  ⇒  f é função de fitness ou função objetivo
```