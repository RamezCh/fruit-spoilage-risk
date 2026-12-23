# 5. Quantiles, percentiles and the median

> Line everybody up by size and ask who stands at a given place.

**The story behind it:** [The value in the middle](../history/05-quantiles-and-percentiles.md)

## Intuition

Let all values queue up by size. The one in the middle is the **median**. The one a quarter of the way along is the 25 % quantile. No arithmetic is needed, only sorting and counting.

That makes quantiles calm. If the largest value becomes a hundred times larger, it still stands at the end of the queue and the median does not move. The mean runs after it. The picture shows this with our light readings.

![Quantiles, percentiles and the median: All rows stand in a queue and we read off who is in the middle. The mean is far to the right of the median, because a few bright tomatoes pull it.](../images/05-quantiles-and-percentiles.png)

*What to see: All rows stand in a queue and we read off who is in the middle. The mean is far to the right of the median, because a few bright tomatoes pull it.*

## The maths

The $q$-quantile $x_q$ is a value with a share $q$ of the data at or below it:

$$x_q=\min\lbrace x: F(x)\ge q\rbrace,\qquad F(x)=\frac{\text{number of values}\le x}{n}$$

The **quartiles** are the quantiles for 0.25, 0.5 and 0.75. Their distance $x_{0.75}-x_{0.25}$ is the *interquartile range*, a spread that ignores extremes. The middle 95 % lie between $x_{0.025}$ and $x_{0.975}$.

## Worked example

Light in lux: 5, 10, 13, 15, 250. The median is 13. The mean is $293/5=58.6$, larger than four of the five values.

## In our project

- **Light:** median 12.9 lux, mean 23.8 lux. A few tomatoes above 90 lux pull the mean up. Three quarters of all rows are below 15.4.
- **Humidity:** the median, the 75 % quantile and the maximum are all 95 %. The sensor sits at its limit.
- **Bootstrap:** the interval runs from the 2.5 % to the 97.5 % quantile of 2,000 draws, see [Bootstrap and confidence intervals](81-bootstrap.md).

## Common trap

Small samples have no reliable extreme quantiles. The 97.5 % quantile of 20 values rests on a single one.

## Check yourself

Ten people earn 2,000 each. One of them wins a million. What happens to median and mean?
<details><summary>Answer</summary>

The median stays at 2,000. The mean jumps to about 102,000.
</details>

---

← [Histograms and the normal distribution](04-histograms-and-normal-distribution.md) · [All lessons](../README.md) · [Correlation: Pearson and Spearman](06-correlation.md) →
