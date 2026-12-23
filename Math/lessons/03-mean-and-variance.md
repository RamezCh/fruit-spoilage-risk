# 3. Mean, variance and standard deviation

> The mean says where the data sit. The standard deviation says how far they usually stray.

**The story behind it:** [Why astronomers stopped picking their favourite number](../history/03-mean-and-variance.md)

## Intuition

Put equal weights on a ruler, one at each data value. The **mean** is the point where the ruler balances. Move one weight far to the right and the balance point follows.

Two data sets can balance at the same point and still look different: one huddled together, one spread out. To measure spread we ask how far each point is from the mean. Simply averaging those distances with their signs gives zero, because left and right cancel. So we square them first. In the picture each squared distance is a real square, and the variance is the average square. The standard deviation is the side length of that average square, which brings us back to the original unit.

![Mean, variance and standard deviation: On the left the ruler balances at 5. On the right each distance from 5 becomes a real square, and the largest distance clearly dominates.](../images/03-mean-and-variance.png)

*What to see: On the left the ruler balances at 5. On the right each distance from 5 becomes a real square, and the largest distance clearly dominates.*

## The maths

$$\bar x=\frac1n\sum_{i=1}^n x_i,\qquad s^2=\frac{1}{n-1}\sum_{i=1}^n (x_i-\bar x)^2,\qquad s=\sqrt{s^2}$$

**Why the mean?** It is the number $c$ that minimizes $\sum_i (x_i-c)^2$. Set the derivative to zero: $-2\sum_i(x_i-c)=0$, so $c=\bar x$.

**Why $n-1$?** We measure distances from $\bar x$, which was itself fitted to the data and therefore sits a little too close to them. Dividing by $n-1$ corrects this exactly on average: $E[s^2]=\sigma^2$.

## Worked example

Values 2, 4, 9. Mean $=15/3=5$. Deviations: $-3,-1,4$. Squares: 9, 1, 16, sum 26. Variance $=26/2=13$, standard deviation $\approx3.61$.

## In our project

Every "± " in the report is a standard deviation. "99.34 ± 0.15 %" means that the ten MLP runs averaged 99.34 % and typically differed from that by 0.15 points. The same two numbers are used to standardize the sensor inputs, see [Standardization](28-standardization.md).

## Common trap

Standard deviation describes the spread of **single values**. The uncertainty of the **mean** is smaller, see [Standard error and the law of large numbers](79-standard-error.md). Mixing up the two makes results look far better or far worse than they are.

## Check yourself

Add 10 to every value. What happens to the mean and the standard deviation?
<details><summary>Answer</summary>

The mean rises by 10. The standard deviation does not change, because all distances stay the same.
</details>

---

← [Percentages, percentage points and ratios](02-percentages-and-ratios.md) · [All lessons](../README.md) · [Histograms and the normal distribution](04-histograms-and-normal-distribution.md) →
