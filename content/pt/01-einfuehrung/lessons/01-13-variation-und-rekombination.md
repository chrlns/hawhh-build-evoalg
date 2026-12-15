A natureza produz (involuntariamente) ocasionalmente erros ao copiar o código genético: o DNA não é copiado perfeitamente, e a cópia contém às vezes erros menores — as chamadas **mutações**. As mutações podem afetar o organismo, tanto de forma positiva quanto negativa:

- Mutações negativas se desenvolvem de forma desvantajosa em comparação com variantes não mutadas (por exemplo, na capacidade reprodutiva ou na característica de camuflagem).
- Mutações positivas criam uma vantagem de sobrevivência e se propagam. É assim que, por exemplo, bactérias conseguem se adaptar rapidamente a antibióticos: apenas bactérias com mutação vantajosa sobrevivem ao tratamento e são resistentes.

Na natureza, ocorre uma **seleção implícita** por meio da sobrevivência; essa seleção forma o ponto de partida para a próxima geração.

Os EA usam a mutação como um passo importante para introduzir **variação** na população: pequenas alterações aleatórias em dimensões individuais de uma possível solução trazem a heurística para os EA. A seleção, por outro lado, ocorre nos EA de forma **explícita**: por meio da avaliação dos indivíduos pela função objetivo, o EA pode decidir quais candidatos a solução descartar e quais transferred para a próxima geração. A sobrevivência dos melhores candidatos, porém, não é obrigatória — os EA também podem atingir o objetivo apenas com crossover e herança.

Na natureza, os organismos bem-sucedidos conseguem acasalar (na reprodução sexuada) ou sobreviver até produzir descendentes (por exemplo, bactérias). Nesse processo, o código genético dos pais é mantido ou **combinado**, para gerar um genoma adaptado para a descendência.

Os EA também usam esse princípio. A ideia: indivíduos que já estão bem próximos da solução procurada (com base no resultado da função de aptidão) podem ser **combinados**, para chegar ainda mais perto do ótimo.