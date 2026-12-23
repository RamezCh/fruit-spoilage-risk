# 9. Conditional probability and independence

> Zoom in on the cases you know about, then count again. If nothing changes, the two things are independent.

**The story behind it:** [The interrupted game](../history/09-conditional-probability-and-independence.md)

## Intuition

All fruit rows are a big square. "Bananas" is one strip of it. A **conditional probability** forgets everything outside the strip and asks: which part of the strip is Bad? The picture shows this zoom.

Sometimes the zoom changes nothing. Whether a coin shows heads does not depend on the weather. Then the two events are **independent**, and the probability of both is simply the product.

![Conditional probability and independence: First all rows, then only the bananas. Inside the strip the share of Bad is 0.32 and no longer 0.44.](../images/09-conditional-probability-and-independence.png)

*What to see: First all rows, then only the bananas. Inside the strip the share of Bad is 0.32 and no longer 0.44.*

## The maths

$$P(A\mid B)=\frac{P(A\text{ and }B)}{P(B)}$$

$A$ and $B$ are independent exactly if $P(A\mid B)=P(A)$, which means

$$P(A\text{ and }B)=P(A)P(B)$$

The usual assumption about data is **i.i.d.**: *independent and identically distributed*. Every row comes from the same source and no row tells you anything about another. Then the probability of the whole table is a product over rows. Without this step there would be no log loss as a simple sum.

## Worked example

1,600 rows, 255 bananas, 82 of them Bad. $P(\text{banana})=0.159$, $P(\text{Bad and banana})=82/1600=0.051$. So $P(\text{Bad}\mid\text{banana})=0.051/0.159=0.32$, while $P(\text{Bad})=0.44$. Fruit and label are not independent.

## In our project

The whole task is a conditional probability: $P(\text{Bad}\mid\text{inputs})$. And the i.i.d. assumption is our weakest point. Rows from one recording session probably resemble each other, see [Dependent rows and effective sample size](83-dependent-rows.md).

## Common trap

$P(A\mid B)$ and $P(B\mid A)$ are different. 32 % of the bananas are Bad, but only $82/699=12$ % of the Bad rows are bananas. How to turn one into the other is the subject of [Bayes' rule and priors](62-bayes-rule-and-priors.md).

## Check yourself

You toss a fair coin five times and get five heads. What is the chance of heads now?
<details><summary>Answer</summary>

Still 0.5. The tosses are independent, the coin has no memory.
</details>

---

← [Probability and the Bernoulli distribution](08-probability-and-bernoulli.md) · [All lessons](../README.md) · [Expected value and the rules of variance](10-expected-value.md) →
