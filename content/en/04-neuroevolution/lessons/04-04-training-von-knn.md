For training an MLP, a **gradient descent method** is used in most cases, such as the backpropagation algorithm.

As will be shown in the next chapter, however, **evolutionary algorithms** can also be used to train ANNs — both for the weights and (in the case of the NEAT algorithm) for the topology of the network. Evolutionary methods require no differentiability for this and work directly on the evaluation of the network (e.g. the score achieved in a simulation).

:::note{title="Status of the script draft"}
The sections "Training the weights with GA" (incl. Enforced Sub-Populations) and "Other direct encodings" (incl. CMA-ES) are currently still placeholders in the template script.
:::