# 82. Paired comparison

> Let both compete under the same conditions and look only at the difference.

**The story behind it:** [A brewer called Student](../history/82-paired-comparison.md)

## Intuition

Which shoe sole lasts longer? If one group of children wears sole A and another sole B, the wild children spoil the comparison. Better: every child wears **A on one foot and B on the other**. Then wildness cancels out, and what remains is the difference between the soles.

Our "children" are test rows. Some are difficult for both models. If we compare row by row, this shared difficulty disappears. The picture shows how much narrower the uncertainty becomes.

![Paired comparison: The same ten numbers twice. Only the connecting lines show that model B is better. For our models pairing makes the interval much narrower.](../images/82-paired-comparison.png)

*What to see: The same ten numbers twice. Only the connecting lines show that model B is better. For our models pairing makes the interval much narrower.*

## The maths

For row $i$ let $a_i$ and $b_i$ be the losses of the two models and $d_i=a_i-b_i$. Then

$$\mathrm{Var}(\bar a-\bar b)=\frac{1}{n}\left(\sigma_a^2+\sigma_b^2-2\rho\sigma_a\sigma_b\right)$$

$\rho$ is the correlation between the losses of the two models. The more alike they are, the more is subtracted. Treating the two results as independent leaves out the last part and makes the uncertainty look too large.

## Worked example

Two models on five rows: $a=(1,0,3,2,5)$, $b=(0.8,0,2.9,1.7,4.6)$. The values vary strongly, from 0 to 5. The differences are $(0.2,0,0.1,0.3,0.4)$: small, but almost always in the same direction.

## In our project

On the 3,115 rows we averaged the mistakes of the ten seeds per row and calculated the differences. The mistakes of the two methods are correlated with **0.69**. Standard error of the difference if one ignores the pairs: 0.16 points. With pairs: **0.095** points. The lead of 0.25 points is then 2.7 instead of 1.6 standard errors. Without pairing we would not have seen it.

Only **53** of the 3,115 rows make any difference at all between the two methods.

All folds and the test sets are the same for all models for this reason.

## Common trap

Judging by whether the two separate error bars overlap. For paired data they are the wrong picture. Draw the error bar of the difference.

## Check yourself

When does pairing bring nothing?
<details><summary>Answer</summary>

If the two results are not correlated ($\rho=0$). Then there is no shared difficulty that could cancel out.
</details>

---

← [Bootstrap and confidence intervals](81-bootstrap.md) · [All lessons](../README.md) · [Dependent rows and effective sample size](83-dependent-rows.md) →
