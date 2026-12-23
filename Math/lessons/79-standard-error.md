# 79. Standard error and the law of large numbers

> How far might your average be from the truth, just by luck?

**The story behind it:** [The most dangerous equation](../history/79-standard-error.md)

## Intuition

Toss a coin ten times: 7 heads are nothing special. Toss it 1,000 times: 700 heads would be a sensation. Averages of many trials settle down. That is the **law of large numbers**.

How quickly? Four times as much data halves the uncertainty. Not twice as much: **four times**. In the picture the paths of many experiments run into a funnel that gets narrower more and more slowly.

![Standard error and the law of large numbers: The paths run into a funnel that narrows more and more slowly. With 400 rows the uncertainty is larger than the error rate itself.](../images/79-standard-error.png)

*What to see: The paths run into a funnel that narrows more and more slowly. With 400 rows the uncertainty is larger than the error rate itself.*

## The maths

If single values have standard deviation $\sigma$, the average of $n$ independent ones has

$$SE=\frac{\sigma}{\sqrt n}$$

**Why the root?** Variances of independent values add: $\mathrm{Var}(\sum x_i)=n\sigma^2$. Divide the sum by $n$, and the variance by $n^2$: $\sigma^2/n$. Take the root.

For a **share** such as an error rate $e$ each row is a coin with variance $e(1-e)$:

$$SE=\sqrt{\frac{e(1-e)}{n}}$$

By the central limit theorem about 95 % of such averages lie within $\pm1.96 SE$ of the truth.

## Worked example

Error rate 0.5 %. With 400 rows: $SE=0.35$ %, nearly as large as the error itself. With 3,115 rows: $0.13$ %.

## In our project

This calculation is the reason for the second test set. On 400 rows the MLP makes 3.3 mistakes on average and boosting 2.5. Nobody can rank them on that. Only the 3,115 rows show the small difference.

In cross-validation we use $s/\sqrt5$ over the folds. Since the folds share training rows, this is only a rough value.

## Common trap

For very small shares the $\pm1.96 SE$ rule breaks down. At 0 mistakes it says $\pm0$, which is absurd. A rule of thumb: with 0 mistakes in $n$ rows the error rate may still be up to about $3/n$.

## Check yourself

You want to halve the error bar. How many more rows do you need?
<details><summary>Answer</summary>

Four times as many in total, so three times as many in addition.
</details>

---

← [Binomial distribution and add-one smoothing](78-binomial-and-smoothing.md) · [All lessons](../README.md) · [Confidence intervals](80-confidence-intervals.md) →
