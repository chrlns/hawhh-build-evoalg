Evolutionary algorithms have been used early on to optimize the **connection weights** of ANNs with a fixed structure — for example with differential evolution. But the **structure** (topology) of an ANN also influences the capability and trainability of the network, even though in principle a fully connected ANN with only one hidden layer can approximate any continuous function.

An algorithmic adaptation of the topology is also necessary because manual adaptation works only by trial and error and thus entails considerable human effort. The class of algorithms or ANNs in which both **topology and weights** are evolved is called *Topology and Weight Evolving Artificial Neural Networks* (**TWEANNs**).

The **NEAT** algorithm (*Neuroevolution of Augmenting Topologies*, Stanley & Miikkulainen, 2002) belongs to this class and uses **direct encoding** to represent the nodes and connections of the ANN in the genome. For this, NEAT uses **two separate genomes** for neurons and connections.

NEAT has three essential distinctive features: