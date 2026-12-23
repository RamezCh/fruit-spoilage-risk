# 55. Gradient descent in function space

> Do not adjust weights. Adjust the predictions themselves, and let a tree carry out the correction.

**The story behind it:** [Two views of the same machine](../history/55-functional-gradient-descent.md)

## Intuition

Usually we ask: how should I turn the **knobs** of the model? Boosting asks something bolder: how should the **predictions** change? For every row the answer is simple: this one up, that one down.

So we have a wish list with one arrow per row. But a list only helps with the rows it contains. We need a rule that also works for new rows. A small tree provides it: it is fitted to the arrows and gives neighbouring rows a common correction. The picture shows the arrows and the staircase that follows them.

![Gradient descent in function space: Start with one guess, draw a wish for every row, and let a small tree carry the wishes out.](../images/55-functional-gradient-descent.png)

*What to see: Start with one guess, draw a wish for every row, and let a small tree carry the wishes out.*

## The maths

Treat the predictions $F(\mathbf x_1),\dots,F(\mathbf x_n)$ as $n$ free numbers. The direction of steepest descent for row $i$ is

$$r_i=-\frac{\partial\ell(y_i,F(\mathbf x_i))}{\partial F(\mathbf x_i)}$$

the **pseudo-residual**. For the squared error $\frac12(y-F)^2$ it is $y_i-F(\mathbf x_i)$, the ordinary residual. For log loss it is

$$r_i=y_i-p_i$$

Then fit a small tree $T_m$ to the pairs $(\mathbf x_i,r_i)$ and take a step: $F_m=F_{m-1}+\nu T_m$. This is ordinary gradient descent, only that the step is forced into the shape of a tree.

## Worked example

Three rows with $y=(1,0,1)$ and $p=(0.6,0.3,0.9)$: arrows $(0.4,-0.3,0.1)$. The first row wants up most, the third is nearly satisfied. If the tree puts rows 1 and 3 into one leaf, both go up together.

## In our project

Compare the two methods. The network moves 4,801 weights along the slope. Boosting moves the predictions of all rows along the slope and stores every step as a tree. Both start from the same quantity, $p-y$ or $y-p$. The final model with seed 0 has 69 trees: 69 steps in function space.

## Common trap

A pseudo-residual is not an error in lux or points. It is a wish for the *score* $z$, and it is always between −1 and 1.

## Check yourself

What are the pseudo-residuals of a model that is perfect and sure?
<details><summary>Answer</summary>

All 0. There is nothing left to correct, and new trees stay empty.
</details>

---

← [Gradient boosting](54-gradient-boosting.md) · [All lessons](../README.md) · [Leaf values and split gain](56-leaf-values-and-split-gain.md) →
