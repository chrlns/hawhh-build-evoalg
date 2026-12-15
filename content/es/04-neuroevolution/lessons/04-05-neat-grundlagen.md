Los algoritmos evolutivos se utilizaron desde temprano para optimizar los **pesos de conexión** de ARN con estructura fija — por ejemplo, con Differential Evolution. Pero también la **estructura** (topología) de una ARN influye en la capacidad y la entrenabilidad de la red, incluso si en principio una ARN totalmente conectada con solo una capa oculta puede aproximar cualquier función continua.

Un ajuste algorítmico de la topología también es necesario porque el ajuste manual solo funciona mediante ensayo y error y, con ello, supone un esfuerzo humano considerable. A la clase de algoritmos o ARN en las que evolucionan tanto la **topología como los pesos** se las denomina *Topology and Weight Evolving Artificial Neural Networks* (**TWEANNs**).

El algoritmo **NEAT** (*Neuroevolution of Augmenting Topologies*, Stanley y Miikkulainen, 2002) pertenece a esta clase y utiliza **codificación directa** para representar los nodos y las conexiones de la ARN en el genoma. Para ello NEAT utiliza **dos genomas separados** para neuronas y conexiones.

NEAT posee tres peculiaridades esenciales: