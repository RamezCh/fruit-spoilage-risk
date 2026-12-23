# 27. Skewness and the log transform

> If a few giants stretch the scale, take the logarithm and everybody becomes visible again.

**The story behind it:** [Why incomes are not bells](../history/27-skewness-and-log-transform.md)

## Intuition

Photograph a mouse next to an elephant and you see the elephant. Many measurements are like that: most are small, a few enormous. The distribution has a long tail on one side. It is **skewed**.

The logarithm compares *ratios* instead of differences. From 5 to 10 is then as far as from 100 to 200. The giants move closer and the crowd of small values spreads out. The picture shows our light readings before and after.

![Skewness and the log transform: Before, nearly everybody is squeezed into a few bars. After the logarithm the crowd spreads out and the bright tomatoes form a visible group.](../images/27-skewness-and-log-transform.png)

*What to see: Before, nearly everybody is squeezed into a few bars. After the logarithm the crowd spreads out and the bright tomatoes form a visible group.*

## The maths

$$\text{skewness}=\frac{1}{n}\sum_i\left(\frac{x_i-\bar x}{s}\right)^3$$

The third power keeps the sign. A long tail to the right gives a positive value, a symmetric distribution 0. The transform is

$$x'=\log(1+x)$$

The $1+$ makes zero possible: $\log(1+0)=0$. The way back is $x=e^{x'}-1$.

## Worked example

10 lux becomes $\log11=2.40$, 20 lux becomes 3.04, 250 lux becomes 5.53. The distance between 10 and 250 shrinks from 240 to 3.1.

## In our project

Light has a skewness of **3.9** on the development rows. After the transform it is **2.5**: better, but still skewed, because the bright tomatoes are a separate group and not just a long tail. The value of 253 lux is 5.1 standard deviations above the mean before the transform and 3.9 after.

Trees do not notice the transform at all, see [Ranks and monotone functions](07-ranks-and-monotone-functions.md). It is there for the network and logistic regression.

## Common trap

A logarithm does not make everything normal. It helps with long right tails of positive numbers. For left tails, such as our humidity below 95 %, it makes things worse.

## Check yourself

Average the logs of 1 and 100 and transform back. Do you get the mean?
<details><summary>Answer</summary>

No. $\log1=0$ and $\log100=4.6$, average 2.3, back: 10. That is the *geometric* mean. The ordinary mean is 50.5.
</details>

---

← [One-hot encoding](26-one-hot-encoding.md) · [All lessons](../README.md) · [Standardization](28-standardization.md) →
