# 81. Bootstrap and confidence intervals

> You have only one data set. Pretend it is the world, and draw new ones from it.

**The story behind it:** [The method with the wrong name and the right idea](../history/81-bootstrap.md)

## Intuition

How much would our result change with other test rows? We cannot collect new ones. But we can put all our rows into a bag, draw one, write it down, **put it back**, and repeat until we have as many as before. Some rows appear twice, others not at all. This is a new, plausible data set. Calculate the result again. Do that 2,000 times and look at the spread.

It feels like pulling yourself up by your own bootstraps. It works because the sample is our best picture of the world.

![Bootstrap and confidence intervals: Some rows are drawn twice and some not at all. With 400 rows the difference between the models could be zero, with 3,115 rows it is clearly above.](../images/81-bootstrap.png)

*What to see: Some rows are drawn twice and some not at all. With 400 rows the difference between the models could be zero, with 3,115 rows it is clearly above.*

## The maths

For $b=1,\dots,B$ draw $n$ rows with replacement and compute the statistic $\hat\theta^{\ast}_b$. The simple 95 % interval runs from the 2.5 % to the 97.5 % quantile of these values.

**How many different rows are in one draw?** A given row is missed with probability $(1-\frac1n)^n\approx e^{-1}=0.368$. So a bootstrap sample contains about 63 % of the rows.

**Paired comparison.** To compare two models, draw *rows* and keep both results for each row together. A difficult row then counts for both, and its difficulty cancels in the difference:

$$\bar d^{\ast}=\frac1n\sum_{i\in\text{draw}}\left(\text{error}_i^{MLP}-\text{error}_i^{boost}\right)$$

## Worked example

Differences for five rows: $0,0,1,0,0$. The mean is 0.2. A draw may contain the 1 not at all, once or twice, so the mean jumps between 0, 0.2 and 0.4. With five rows we know little.

## In our project

2,000 draws. On 400 rows the difference in the error rate is 0.20 points with an interval from −0.20 to 0.68: zero is inside, a **tie**. On 3,115 rows it is 0.25 points, from 0.08 to 0.45: zero is outside, boosting is **slightly better**.

## Common trap

The bootstrap treats rows as independent. Our readings probably come from a few sessions and resemble each other. The true interval is then wider.

## Check yourself

Does a bootstrap with 100,000 draws make the interval much narrower than one with 2,000?
<details><summary>Answer</summary>

No. More draws only make the limits steadier. The width depends on the number of *rows*.
</details>

---

← [Confidence intervals](80-confidence-intervals.md) · [All lessons](../README.md) · [Paired comparison](82-paired-comparison.md) →
