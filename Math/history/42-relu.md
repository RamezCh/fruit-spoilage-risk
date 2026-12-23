# The simplest idea arrived last

**The maths behind it:** [The ReLU activation](../lessons/42-relu.md)

**The early appearance.** In 1941 Alston Householder, working on a mathematical theory of nerve networks, used a function that is zero below a threshold and rises in a straight line above it. In 1969 Kunihiko Fukushima in Japan used the same shape in a layered network for seeing, inspired by experiments on the eye. He later built the *neocognitron*, a forerunner of today's image networks. For the hidden layers of that time the smooth S-curves won.

**The reason for the delay.** Everyone believed a function needs a derivative everywhere to be trained by gradients. A corner looked wrong. And who wants a neuron that says nothing for half of all inputs?

**The rediscovery.** In 2000 Richard Hahnloser and colleagues used the shape to describe biological circuits. Around 2009 to 2011 several groups noticed that networks simply learned better with it: Kevin Jarrett and colleagues in 2009, Vinod Nair and Geoffrey Hinton in 2010, and Xavier Glorot, Antoine Bordes and Yoshua Bengio in 2011. The last ones pointed out that silence is a virtue: in the brain, too, only a small share of the cells is active at any time.

**The breakthrough.** The network that won ImageNet in 2012 used ReLU. Its authors reported that a test network reached the same error about six times faster than with the older tanh function.

**Today** language models mostly use smooth relatives with names such as GELU and SwiGLU.

**Sources**

- Householder, A. S. (1941). A theory of steady-state activity in nerve-fiber networks. *Bulletin of Mathematical Biophysics*, 3.
- Fukushima, K. (1969). Visual feature extraction by a multilayered network of analog threshold elements. *IEEE Transactions on Systems Science and Cybernetics*, 5.
- Nair, V., & Hinton, G. E. (2010). Rectified linear units improve restricted Boltzmann machines. *ICML*.

---

← [Neurons, layers and the MLP](41-neurons-and-layers.md) · [All lessons](../README.md) · [Backpropagation](43-backpropagation.md) →
