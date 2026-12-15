## O teorema No-Free-Lunch

> "All optimization algorithms perform equally well when averaged over all possible problems."
> — Wolpert e Macready, 1997

Por que, então, ainda se preocupar com algoritmos de otimização?

- Para **problemas específicos**, o algoritmo A pode ser melhor que o algoritmo B.
- Afirmações gerais como "o algoritmo C é o melhor EA" são difíceis.
- DE é, por exemplo, melhor do que a adivinhação aleatória (Random Search)? O teorema NFL diz: na média, **não**! DE **pode**, porém, ser melhor para problemas específicos — talvez também para os que nos interessam tipicamente.
- Portanto, não existe um algoritmo que seja melhor do que qualquer outro para **todos** os problemas de otimização. Mas existe um algoritmo que é melhor para uma **subconjunto definido** de problemas.
- Nossa tarefa: **encontrar EA que funcionem bem em um conjunto definido de problemas de otimização.**

## Delimitar afirmações corretamente

Quem testa algoritmos apenas em um subconjunto de problemas só pode fazer afirmações **apenas sobre esse subconjunto**:

- Assim **não**: "Vemos, portanto, que A é melhor que B para a otimização de funções."
- Em vez disso, **assim sim**: "Vemos, portanto, que A é melhor que B para a otimização das funções investigadas neste trabalho."