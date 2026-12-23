# 42. The ReLU activation

> Let positive numbers through, set negative ones to zero. That one bend is enough.

**The story behind it:** [The simplest idea arrived last](../history/42-relu.md)

## Intuition

A one-way valve: water flows forward freely, backwards not at all. That is **ReLU**, the *rectified linear unit*. Below zero it is silent, above zero it passes the value on unchanged.

It looks too simple to be useful. But add several such bends at different places, with different slopes, and you can build any zigzag line. With enough pieces a zigzag looks like a smooth curve. The picture builds a curve from a few ReLUs.

![The ReLU activation: ReLU is silent below zero and passes everything above. A few bends added together make a hat, and seven imitate a wave.](../images/42-relu.png)

*What to see: ReLU is silent below zero and passes everything above. A few bends added together make a hat, and seven imitate a wave.*

## The maths

$$h(z)=\max(0,z),\qquad h'(z)=1\text{ for }z\gt0,\quad 0\text{ for }z\lt0$$

At $z=0$ there is a corner. Software simply uses 0 there, which causes no trouble.

**Why not the sigmoid inside the network?** Its slope is at most $1/4$. Send an error back through ten layers and it can shrink by $(1/4)^{10}\approx10^{-6}$: the **vanishing gradient**. An active ReLU has slope 1 and passes the error on undamped.

A network of ReLUs is a continuous function made of flat pieces. Each piece belongs to one pattern of active and silent neurons.

## Worked example

A hat out of three bends: $h(x)-2h(x-1)+h(x-2)$. At $x=0.5$: $0.5$. At $x=1$: $1$. At $x=1.5$: $1.5-1=0.5$. At $x=3$: $3-4+1=0$.

## In our project

Both hidden layers use ReLU. In the formula for the error, $\mathrm{ReLU}'(\mathbf z)$ is a vector of ones and zeros: silent neurons pass nothing back. Because ReLU silences about half of the signals, the starting weights must be larger, see [Weight initialization](49-weight-initialization.md).

## Common trap

**Dead neurons.** If a neuron is negative for every row, its slope is always 0 and it never learns again. Large learning rates cause this.

## Check yourself

Why can a network with ReLU never output a perfect jump?
<details><summary>Answer</summary>

It is continuous. It can only imitate a jump with a very steep piece. Trees can jump, see [Inductive bias](69-inductive-bias.md).
</details>

---

← [Neurons, layers and the MLP](41-neurons-and-layers.md) · [All lessons](../README.md) · [Backpropagation](43-backpropagation.md) →
