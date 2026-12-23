# 7. Ranks and monotone functions

> Keep the order and forget the distances. Many methods need nothing else.

**The story behind it:** [Counting places instead of measuring](../history/07-ranks-and-monotone-functions.md)

## Intuition

After a race you may know the times, or only who came first, second and third. The second list is the **ranks**. It loses the distances but keeps the order.

Now stretch the time axis like rubber. The times change, the ranks do not. A rule that never swaps the order of two values is called **monotone**. The picture sends the same points through a logarithm: the distances shrink on the right, but nobody overtakes anybody.

![Ranks and monotone functions: The logarithm changes every distance, but no line crosses another. So the ranks stay the same.](../images/07-ranks-and-monotone-functions.png)

*What to see: The logarithm changes every distance, but no line crosses another. So the ranks stay the same.*

## The maths

A function $g$ is increasing if $a\lt b$ always gives $g(a)\lt g(b)$. Then $\text{rank}(g(x_i))=\text{rank}(x_i)$. Everything that depends only on ranks stays the same.

Without ties, Spearman's correlation can be written with the rank differences $d_i$:

$$\rho=1-\frac{6\sum_i d_i^2}{n(n^2-1)}$$

## Worked example

Ranks $(1,2,3,4)$ and $(2,1,3,4)$: $d=(-1,1,0,0)$, so $\sum d^2=2$ and $\rho=1-\frac{12}{60}=0.8$.

## In our project

Four things depend on order only:

- **Spearman correlation**, see [Correlation: Pearson and Spearman](06-correlation.md).
- **Tree cuts:** taking the logarithm of light changes no split, see [Decision trees](51-decision-trees.md).
- **AUC:** any increasing change of the scores gives the same value, see [ROC curve and AUC](74-roc-and-auc.md).
- **The sigmoid** is increasing, so $p\gt0.5$ is the same decision as $z\gt0$.

The network does care about distances. That is why we take the logarithm of light for its sake.

## Common trap

Monotone does not mean linear. "The more, the more" can still level off or explode.

## Check yourself

Is $x^2$ monotone?
<details><summary>Answer</summary>

Only for $x\ge0$. Over all numbers it is not: $-2\lt1$, but $4\gt1$.
</details>

---

← [Correlation: Pearson and Spearman](06-correlation.md) · [All lessons](../README.md) · [Probability and the Bernoulli distribution](08-probability-and-bernoulli.md) →
