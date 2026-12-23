# 26. One-hot encoding

> Give every category its own on/off switch, so that no false order sneaks in.

**The story behind it:** [One hot wire among cold ones](../history/26-one-hot-encoding.md)

## Intuition

Computers want numbers. Suppose you write banana = 1, orange = 2, pineapple = 3, tomato = 4. Now the model believes that a tomato is four times a banana, and that an orange lies between a banana and a pineapple. None of that is true.

Give each fruit its own switch instead. Banana is (1,0,0,0), orange is (0,1,0,0), and so on. In the picture every fruit gets its own axis. All fruits are now equally far apart, as they should be.

![One-hot encoding: Numbering the fruits invents an order. With one switch per fruit, every pair is equally far apart.](../images/26-one-hot-encoding.png)

*What to see: Numbering the fruits invents an order. With one switch per fruit, every pair is equally far apart.*

## The maths

For $K$ categories, category $k$ becomes the unit vector $\mathbf e_k\in\mathbb R^K$. Any two different ones have distance

$$\lVert\mathbf e_j-\mathbf e_k\rVert=\sqrt2$$

In a linear model $\mathbf w\cdot\mathbf e_k=w_k$: every category gets its own offset.

The columns always add up to 1. Together with an intercept that is redundant, because one column can be computed from the others. Classical regression therefore drops one column. With regularization, or in networks and trees, it does no harm to keep all.

## Worked example

Two rows: (orange, 23 °C) and (tomato, 25 °C) become $(0,1,0,0,23)$ and $(0,0,0,1,25)$.

## In our project

Four fruit columns plus four sensor columns give the **8 inputs** of all models. The switch also allows interactions: a neuron or a tree can react to "banana **and** low CO₂", see [Interactions](33-interactions.md).

## Common trap

A column with thousands of categories, such as postcodes, turns into thousands of mostly empty columns. Then other encodings are better.

## Check yourself

When is it right to code categories as 1, 2, 3?
<details><summary>Answer</summary>

When there is a real order, such as small, medium, large. Even then you assume equal steps between them.
</details>

---

← [Permutations and counting](25-permutations-and-counting.md) · [All lessons](../README.md) · [Skewness and the log transform](27-skewness-and-log-transform.md) →
