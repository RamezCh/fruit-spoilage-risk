# 44. Gradient descent, batches and the learning rate

> Feel the slope under your feet, take a step downhill, repeat.

**The story behind it:** [A note by Cauchy and the birth of learning from noise](../history/44-gradient-descent.md)

## Intuition

You stand on a mountain in thick fog and want to reach the valley. You cannot see it, but you can feel which way the ground falls. Take a step that way. Feel again.

**How big a step?** Tiny steps take for ever. Huge steps jump across the valley and may end up higher on the other side. The animation shows three walkers with three step sizes.

**Which ground?** The true slope needs all rows. That is exact but slow. A small random **batch** of rows gives a rough slope at a fraction of the cost. The walk becomes wobbly, but you take twenty steps in the time of one.

![Gradient descent, batches and the learning rate: Small steps walk down calmly, large ones zigzag, and too large ones climb out of the valley.](../images/44-gradient-descent.gif)

*What to see: Small steps walk down calmly, large ones zigzag, and too large ones climb out of the valley.*

## The maths

$$\theta_{t+1}=\theta_t-\eta \frac{1}{|B|}\sum_{i\in B}\nabla\ell_i(\theta_t)$$

$\eta$ is the **learning rate** and $B$ the batch. One pass through all rows is an **epoch**. The batch slope is right on average, and its noise shrinks like $1/\sqrt{|B|}$.

**The speed limit.** On the bowl $f(x)=\frac\lambda2x^2$ one step gives $x_{t+1}=(1-\eta\lambda)x_t$. This shrinks only if $|1-\eta\lambda|\lt1$, so $\eta\lt2/\lambda$. The steepest direction decides how large a step is safe, the flattest how long it takes.

## Worked example

$f(x)=x^2$, start at 4, slope $2x$. With $\eta=0.1$: $4\to3.2\to2.56$. With $\eta=0.9$: $4\to-3.2\to2.56$, jumping from side to side. With $\eta=1.1$: $4\to-4.8\to5.76$, away from the valley.

## In our project

We tested six learning rates per optimizer. Plain SGD at 0.001 had barely learned after 150 epochs, at 0.1 it was among the best. The final MLP uses batches of 64 rows and at most 300 epochs.

## Common trap

Comparing optimizers at one shared learning rate. You then measure which one happens to like that number.

## Check yourself

1,088 training rows, batch size 64. How many steps is one epoch?
<details><summary>Answer</summary>

17, since $1088/64=17$.
</details>

---

← [Backpropagation](43-backpropagation.md) · [All lessons](../README.md) · [Mini-batches and epochs](45-mini-batches.md) →
