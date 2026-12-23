# 57. Shrinkage

> Trust every new tree only a little.

**The story behind it:** [The baseball players and the shocking theorem](../history/57-shrinkage.md)

## Intuition

You steer a ship. A strong turn of the wheel at each small error makes you swerve. Small corrections, repeated often, give a straight course.

In boosting each tree is a correction. The first ones would like to explain everything at once, including the noise. **Shrinkage** multiplies each correction by a small number, so no single tree can take over. Later trees see what is still open and can correct mistakes of the early ones. The price is that more trees are needed.

![Shrinkage: Small steps need more trees. With wrong labels in our data, they also reach a better result and are ruined more slowly.](../images/57-shrinkage.png)

*What to see: Small steps need more trees. With wrong labels in our data, they also reach a better result and are ruined more slowly.*

## The maths

$$F_m=F_{m-1}+\nu T_m,\qquad0\lt\nu\le1$$

In the simplest case, squared error and trees that could fit the residual perfectly, each step leaves $(1-\nu)$ of the error. After $M$ steps

$$\text{remaining error}=(1-\nu)^M\approx e^{-\nu M}$$

So $\nu$ and $M$ work together: **half the step needs about twice as many trees**. $\nu M$ measures how far the model has travelled from "average for all" to "fits everything".

## Worked example

$\nu=0.3$: after 10 trees $0.7^{10}=2.8$ % of the error is left. $\nu=0.05$: after 10 trees $0.95^{10}=60$ %. It needs about 70 trees to get to 2.8 %.

## In our project

With 31 leaves and clean labels, $\nu=0.3$ was best at 23 trees (loss 0.024) and $\nu=0.05$ at 177 trees (0.022). With 10 % wrong labels the difference became serious: at 400 trees the fast version had climbed to 0.33, the slow one was still at 0.13. The search chose $\nu=0.24$ with small trees of 7 leaves and early stopping.

## Common trap

Changing $\nu$ and keeping the number of trees. You then compare a finished model with a half-finished one.

## Check yourself

Why is shrinkage called *implicit* regularization?
<details><summary>Answer</summary>

No penalty is added to the loss. The model stays simple because of the way it is built: slowly, and stopped in time.
</details>

---

← [Leaf values and split gain](56-leaf-values-and-split-gain.md) · [All lessons](../README.md) · [Histogram binning](58-histogram-binning.md) →
