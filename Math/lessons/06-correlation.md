# 6. Correlation: Pearson and Spearman

> A number between −1 and 1 that says whether two things rise and fall together.

**The story behind it:** [Peas, parents and the search for "co-relation"](../history/06-correlation.md)

## Intuition

Split a scatter plot into four quarters at the two means. Points in the upper right and lower left say "both high" or "both low": they vote **plus**. Points in the other two quarters vote **minus**. Points far from the centre have a louder vote. Correlation is the result of the vote, scaled to lie between −1 and 1.

**Pearson** looks for a straight line. **Spearman** first replaces every value by its rank (smallest = 1, next = 2, …). Then it only matters whether one goes up when the other goes up, not whether the path is straight.

![Correlation: Pearson and Spearman: Points in the plus quarters outvote the others. A curve can rise all the way and still miss a Pearson value of 1. For bananas low CO₂ goes with Bad, for pineapples it is mostly high CO₂.](../images/06-correlation.png)

*What to see: Points in the plus quarters outvote the others. A curve can rise all the way and still miss a Pearson value of 1. For bananas low CO₂ goes with Bad, for pineapples it is mostly high CO₂.*

## The maths

$$r=\frac{\sum_i (x_i-\bar x)(y_i-\bar y)}{\sqrt{\sum_i (x_i-\bar x)^2}\sqrt{\sum_i (y_i-\bar y)^2}}$$

This is the cosine of the angle between the two centred data vectors, see [Vectors, dot products and matrices](19-vectors-and-matrices.md). That explains the limits: a cosine is never larger than 1.

Spearman's $\rho$ is the same formula applied to the ranks. It is unchanged by any increasing transformation such as a logarithm.

## Worked example

$x=(1,2,3,4)$ and $y=(1,8,27,64)$. The relation always increases but is curved. Pearson gives $r\approx0.95$. The ranks are identical, so Spearman gives exactly 1.

## In our project

The Spearman correlation between CO₂ and risk is about **0**. That looks like "CO₂ does not matter". But within one fruit it matters a lot: *low* CO₂ is Bad for bananas and *high* CO₂ is Bad for pineapples. The two effects cancel in the overall number, see [Interactions](33-interactions.md).

## Common trap

1. **Zero correlation is not independence.** A perfect U-shape has correlation 0.
2. **Correlation is not causation.** Both can be driven by a third thing.

## Check yourself

You take the logarithm of light. Which correlation with risk changes, Pearson or Spearman?
<details><summary>Answer</summary>

Pearson changes. Spearman does not, because the logarithm keeps the order of the values.
</details>

---

← [Quantiles, percentiles and the median](05-quantiles-and-percentiles.md) · [All lessons](../README.md) · [Ranks and monotone functions](07-ranks-and-monotone-functions.md) →
