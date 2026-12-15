Algoritmos evolutivos já foram usados cedo para otimizar os **pesos de conexão** de RNA com estrutura fixa — por exemplo, com Differential Evolution. Mas também a **estrutura** (topologia) de uma RNA influencia a capacidade de desempenho e a treinabilidade da rede, mesmo que, em princípio, uma RNA totalmente conectada com apenas uma camada oculta possa aproximar qualquer função contínua.

Um ajuste algorítmico da topologia é necessário também porque o ajuste manual funciona apenas por tentativa e erro e, com isso, significa um esforço humano considerável. À classe de algoritmos ou de RNA nas quais **tanto a topologia quanto os pesos** são evoluídos, chama-se *Topology and Weight Evolving Artificial Neural Networks* (**TWEANNs**).

O algoritmo **NEAT** (*Neuroevolution of Augmenting Topologies*, Stanley & Miikkulainen, 2002) pertence a essa classe e usa a **codificação direta** para representar os nós e as conexões da RNA no genoma. Para isso, o NEAT usa **dois genomas separados** para neurônios e conexões.

O NEAT possui três particularidades essenciais: