# 52. Gini impurity

> How often would two random draws from a box disagree? Good questions make this rare.

**The story behind it:** [One name, two measures](../history/52-gini-impurity.md)

## Intuition

Put your hand into a box and take out two balls, one after the other, putting the first one back. In a box with only white balls they always match. In a box with half white and half black they differ every second time. This **chance of disagreement** is the Gini impurity.

A tree looks for the question after which the boxes are as pure as possible. The picture shows the real first questions for our four fruits. For oranges one question about light makes both boxes completely pure.

![Gini impurity: Our real data. For oranges one question about light separates Good and Bad completely, for the others almost.](../images/52-gini-impurity.png)

*What to see: Our real data. For oranges one question about light separates Good and Bad completely, for the others almost.*

## The maths

With the share $p$ of Bad in a box:

$$G=p(1-p)+(1-p)p=2p(1-p)=1-p^2-(1-p)^2$$

A cut is judged by the weighted average of the two new boxes:

$$\text{gain}=G-\frac{n_L}{n}G_L-\frac{n_R}{n}G_R$$

The gain is never negative, because $2p(1-p)$ is a hill (concave) and the average of two points on a hill lies below the hill.

## Worked example

255 bananas, 82 Bad: $G=2\cdot0.322\cdot0.678=0.436$. The question "CO₂ at most 295?" gives a box of 77 with 75 Bad ($G=0.051$) and a box of 178 with 7 Bad ($G=0.076$). Weighted: $0.302\cdot0.051+0.698\cdot0.076=0.068$. Gain: **0.368**.

## In our project

We used this in Section 1.5 of the notebook, where one small tree per fruit revealed the rules behind the labels. **Boosting does not use Gini.** Its trees are fitted to slopes and use the gain from [Leaf values and split gain](56-leaf-values-and-split-gain.md).

Entropy is an alternative measure with nearly the same shape, see [Entropy and KL divergence](36-entropy-and-kl-divergence.md). In practice both choose almost the same cuts.

## Common trap

A greedy search takes the best *next* question, not the best tree. For the XOR pattern in [Interactions](33-interactions.md) no first cut helps, so a greedy tree sees no reason to start.

## Check yourself

What is the impurity of a box with 90 Good and 10 Bad?
<details><summary>Answer</summary>

$2\cdot0.1\cdot0.9=0.18$.
</details>

---

← [Decision trees](51-decision-trees.md) · [All lessons](../README.md) · [Taylor approximation and Newton's method](53-taylor-and-newton.md) →
