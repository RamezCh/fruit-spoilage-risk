# 4. Histograms and the normal distribution

> Sort values into bins and count. If many small independent effects add up, the picture becomes a bell.

**The story behind it:** [The gambler's formula, the astronomer's curve and the banknote](../history/04-histograms-and-normal-distribution.md)

## Intuition

A list of 1,600 numbers tells you nothing at a glance. Sort them into bins, stack them up, and a **shape** appears: one hill, two hills, a long tail.

One shape appears again and again. Drop a ball through rows of pegs. At each peg it bounces left or right by chance. To land far out it must bounce the same way almost every time, which is rare. To land in the middle, lefts and rights must roughly cancel, and there are many ways to do that. The result is a **bell**. In the picture you can watch the average of dice turn into a bell as more dice are added.

![Histograms and the normal distribution: One die is flat. Average more dice and the bars grow into the bell curve, which also gets narrower.](../images/04-histograms-and-normal-distribution.png)

*What to see: One die is flat. Average more dice and the bars grow into the bell curve, which also gets narrower.*

## The maths

The normal density with mean $\mu$ and standard deviation $\sigma$ is

$$f(x)=\frac{1}{\sigma\sqrt{2\pi}}\exp\left(-\frac{(x-\mu)^2}{2\sigma^2}\right)$$

About 68 % of the values lie within one $\sigma$ of the mean, 95 % within 1.96 $\sigma$, and 99.7 % within 3 $\sigma$.

**Central limit theorem.** For independent values with mean $\mu$ and finite variance $\sigma^2$, the average of $n$ of them approaches a normal distribution with mean $\mu$ and standard deviation $\sigma/\sqrt n$, whatever shape the single values had.

## Worked example

One die has mean 3.5 and standard deviation 1.71. The average of 25 dice has standard deviation $1.71/5=0.34$. So about 95 % of such averages fall between $3.5-0.67$ and $3.5+0.67$.

## In our project

Our histograms showed what tables hid: humidity piles up at 95 %, light has a long right tail, and for oranges the Good and Bad readings do not overlap at all. The factor 1.96 appears in our approximate 95 % intervals.

## Common trap

"Normal" does not mean "how data should be". Our sensor values are far from normal, and neither the network nor the trees need them to be. The bell is guaranteed for **averages**, not for raw data.

## Check yourself

Two histograms of the same data look different. How can that be?
<details><summary>Answer</summary>

The bins differ. Few wide bins hide detail, many narrow bins show noise. Always try more than one bin width.
</details>

---

← [Mean, variance and standard deviation](03-mean-and-variance.md) · [All lessons](../README.md) · [Quantiles, percentiles and the median](05-quantiles-and-percentiles.md) →
