# What a gas and a chatbot have in common

**The maths behind it:** [Temperature scaling](../lessons/77-temperature-scaling.md)

**Hot gas.** In the 1860s and 1870s James Clerk Maxwell and Ludwig Boltzmann described how energy is distributed among molecules. In the cold nearly all sit in the state of lowest energy. In the heat they spread over many states. The formula contains the energy divided by the temperature. It is the ancestor of the softmax function, and the sigmoid is the case of two states.

**Cooling metal.** In 1983 Scott Kirkpatrick, Daniel Gelatt and Mario Vecchi used an artificial temperature for optimization problems. *Simulated annealing* searches wildly at first and then more and more calmly.

**Networks.** In 1985 the *Boltzmann machine* of David Ackley, Geoffrey Hinton and Terrence Sejnowski brought the temperature into neural networks. In 1999 John Platt fitted a sigmoid to the scores of support vector machines in order to get probabilities. In 2015 Hinton, Oriol Vinyals and Jeff Dean used a high temperature to pass on the knowledge of a large network to a small one.

**The discovery.** In 2017 Chuan Guo, Geoff Pleiss, Yu Sun and Kilian Weinberger showed that modern networks are often far too sure of themselves. They tried several complicated corrections. The simplest one, a single number, was among the best.

**Today** millions of people know the word *temperature* from language models. It is the same knob: low gives predictable text, high gives surprising text.

**Sources**

- Guo, C., et al. (2017). On calibration of modern neural networks. *ICML*.
- Kirkpatrick, S., Gelatt, C. D., & Vecchi, M. P. (1983). Optimization by simulated annealing. *Science*, 220.
- Platt, J. (1999). Probabilistic outputs for support vector machines. In *Advances in Large Margin Classifiers*. MIT Press.

---

← [Calibration and ECE](76-calibration.md) · [All lessons](../README.md) · [Binomial distribution and add-one smoothing](78-binomial-and-smoothing.md) →
