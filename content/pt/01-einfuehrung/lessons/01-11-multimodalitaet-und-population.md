:::note{title="Unimodal? — A prática é multimodal"}
Funções muito simples com apenas um ponto extremo (unimodais) raramente ocorrem na prática. Na maioria das vezes, queremos investigar funções **multimodais**, que possuem vários pontos extremos. Aqui o Hill Climbing chega aos seus limites: por princípio, ele escolhe, devido à estratégia de busca local, o mínimo mais próximo.
:::

Figura: a função Fletcher-Powell é um exemplo de uma função de teste multimodal com muitos mínimos locais.

![Função Fletcher-Powell, representação tridimensional com muitos mínimos locais](../assets/media/fletcher_powell.png)

De volta à imagem do alpinista: suponhamos que o alpinista não esteja sozinho, mas em um grupo maior. Idealmente, todos saltam de paraquedas distribuídos de forma uniforme por toda a cordilheira. Se, então, cada um executar individualmente o algoritmo do alpinista, eles (havendo várias montanhas) aterrissarão em cumes diferentes. No final, eles comparam apenas seus valores de altímetro.

Transposto para algoritmos: não começamos com um único ponto de partida (aleatório), mas com vários pontos de partida, distribuídos, na medida do possível, de forma uniforme por todo o espaço de busca. Esses pontos no espaço de busca são chamados, por analogia à biologia, de **indivíduos** (ou, matematicamente: *candidatos a solução*), e seu conjunto, de **população**. Os EA combinam o princípio básico da adaptação iterativa da solução com a ideia de população — sobre isso, mais detalhes adiante nos [princípios básicos](01-12-iterative-anpassung-und-population.html).