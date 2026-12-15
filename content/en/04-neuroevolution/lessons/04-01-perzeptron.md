Artificial neural networks (ANNs) are modeled on biological neural networks of the kind found in the brains of vertebrates. ANNs — like their biological counterparts — consist of **neurons** that are connected to one another via **synapses**.

An early, simple model of a neuron is the **perceptron**, presented by Frank Rosenblatt in the late 1950s. The perceptron has *n* inputs; each incoming connection is weighted with a real-valued weight `w_i`.

A perceptron computes the weighted sum `z` of its *n* inputs `x`, weighted by `w`:

```text
z = Σ (i=1..n) w_i · x_i  =  wᵀ · x
```

The output `h` of the perceptron is the result of applying the **activation function** `f` to the weighted sum:

```text
h = f(z)
```

:::figure{src="perzeptron.svg" alt="Perceptron: weighted sum of the inputs, passed through the activation function f"}
:::
