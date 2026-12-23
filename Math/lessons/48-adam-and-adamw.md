# 48. Adam and AdamW

> Give every weight its own step size, based on how large its slopes usually are.

**The story behind it:** [A chain of small fixes, and a mistake in every library](../history/48-adam-and-adamw.md)

## Intuition

One hiker walks on a steep cliff and on a flat meadow with the same step length. Dangerous on the cliff, slow on the meadow. **Adam** gives every direction its own shoes: small steps where slopes are usually large, big steps where they are usually tiny.

It keeps two memories for every weight. The first is the average slope (where to go, as in [Momentum](46-momentum.md)). The second is the average *squared* slope (how rough it is here). The step is the first divided by the root of the second.

**AdamW** adds a gentle pull of all weights towards zero, and does it *outside* this division, so that every weight feels the same pull.

![Adam and AdamW: SGD takes tiny or huge steps depending on the slope, Adam's first step always has the same size. In our data Adam is faster, but then overfits.](../images/48-adam-and-adamw.png)

*What to see: SGD takes tiny or huge steps depending on the slope, Adam's first step always has the same size. In our data Adam is faster, but then overfits.*

## The maths

$$m_t=\beta_1m_{t-1}+(1-\beta_1)g_t,\qquad s_t=\beta_2s_{t-1}+(1-\beta_2)g_t^2$$

$$\hat m_t=\frac{m_t}{1-\beta_1^t},\qquad\hat s_t=\frac{s_t}{1-\beta_2^t},\qquad\theta_{t+1}=\theta_t-\eta\frac{\hat m_t}{\sqrt{\hat s_t}+\epsilon}-\eta\lambda\theta_t$$

Usual values: $\beta_1=0.9$, $\beta_2=0.999$, $\epsilon=10^{-8}$. The last term is the W in AdamW; plain Adam has $\lambda=0$.

**Why the correction with $1-\beta^t$?** Both memories start at zero and are too small at first. Dividing repairs that exactly.

## Worked example

First step with slope $g=0.02$: $\hat m=0.02$, $\hat s=0.0004$, root $0.02$. The step is $\eta\cdot1$. With slope 200 it would also be $\eta\cdot1$. Adam's first step does not depend on the size of the slope, only on its sign.

## In our project

Adam got below a loss of 0.05 in 15 epochs, SGD needed 30. But without early stopping it rose from its minimum at epoch 32 to 0.034. It learns quickly and overfits quickly. We use **AdamW**, rate 0.003, with early stopping.

## Common trap

Using Adam with an L2 penalty and expecting weight decay. The penalty is then divided by $\sqrt{\hat s}$ as well, so weights with large slopes are hardly decayed. AdamW fixes exactly this.

## Check yourself

Why does Adam often work with its default settings?
<details><summary>Answer</summary>

Because the step size hardly depends on the scale of the slopes. $\eta$ is roughly the largest distance a weight moves per step.
</details>

---

← [Exponential moving averages](47-moving-averages.md) · [All lessons](../README.md) · [Weight initialization](49-weight-initialization.md) →
