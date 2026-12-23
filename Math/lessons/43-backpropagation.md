# 43. Backpropagation

> Send the error backwards through the network and tell every weight its share of the blame.

**The story behind it:** [The algorithm that was invented again and again](../history/43-backpropagation.md)

## Intuition

A cake tastes bad. Who is to blame? Start at the end and go back. The cake was too dry, because the oven was too hot, because the thermometer was wrong. At every step you ask: *how much did you contribute to the problem behind you?*

A network has thousands of weights. Nudging each one separately and looking at the result would need thousands of runs. Backpropagation gets all answers in **one** backward pass, because all paths share the same last steps and the work is done only once. In the picture numbers flow forward in the upper row and blame flows back in the lower one.

![Backpropagation: Numbers travel to the right and end in the loss. The blame travels back to the left and gives a slope for every weight.](../images/43-backpropagation.png)

*What to see: Numbers travel to the right and end in the loss. The blame travels back to the left and gives a slope for every weight.*

## The maths

Call $\boldsymbol\delta^{(\ell)}=\partial\ell/\partial\mathbf z^{(\ell)}$ the blame of layer $\ell$. The chain rule gives

$$\delta^{(\text{out})}=p-y$$

$$\boldsymbol\delta^{(\ell)}=\left(W^{(\ell+1)\top}\boldsymbol\delta^{(\ell+1)}\right)\odot h'(\mathbf z^{(\ell)})$$

$$\frac{\partial\ell}{\partial W^{(\ell)}}=\boldsymbol\delta^{(\ell)} \mathbf a^{(\ell-1)\top}$$

In words: the blame comes back through the same connections, silent neurons are let off, and a weight is blamed by **blame at its end times signal at its start**.

## Worked example

One hidden neuron. $x=2$, $w_1=0.5$, so $z_1=1$ and $a=1$. Then $w_2=1$, $z=1$, $p=\sigma(1)=0.731$. The truth is $y=1$.

- Output blame: $0.731-1=-0.269$
- Slope for $w_2$: $-0.269\cdot a=-0.269$
- Hidden blame: $w_2\cdot(-0.269)\cdot1=-0.269$
- Slope for $w_1$: $-0.269\cdot x=-0.538$

Both are negative, so both weights should grow. That raises $p$ towards 1.

## In our project

PyTorch does this automatically with `loss.backward()`. It computes all 4,801 slopes for a batch of 64 rows in a fraction of a millisecond.

## Common trap

Backpropagation is not the learning step. It only computes the gradient. Moving the weights is the job of the optimizer, see [Gradient descent, batches and the learning rate](44-gradient-descent.md).

## Check yourself

A hidden neuron is silent for a row ($z\lt0$). What does this row teach the weights leading to it?
<details><summary>Answer</summary>

Nothing. Its ReLU slope is 0, so its blame is 0.
</details>

---

← [The ReLU activation](42-relu.md) · [All lessons](../README.md) · [Gradient descent, batches and the learning rate](44-gradient-descent.md) →
