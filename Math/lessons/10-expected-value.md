# 10. Expected value and the rules of variance

> The long-run average of a chance process, and what happens to spread when you add things.

**The story behind it:** [What is a gamble worth?](../history/10-expected-value.md)

## Intuition

A game pays 10 with probability 0.2 and nothing otherwise. One round gives 10 or 0, never 2. But if you play for ever, you win **2 per round** on average. That is the expected value: the balance point of a probability distribution.

Averages add up without any conditions. Spread is different. If two chance quantities are independent, their ups and downs partly cancel, and the **variances** add, not the standard deviations. In the picture this works like the sides of a right triangle.

![Expected value and the rules of variance: The average win settles at 2, although no round ever pays 2. Means simply add, but spreads add like the sides of a right triangle.](../images/10-expected-value.png)

*What to see: The average win settles at 2, although no round ever pays 2. Means simply add, but spreads add like the sides of a right triangle.*

## The maths

$$E[X]=\sum_x x P(X=x),\qquad \mathrm{Var}(X)=E\left[(X-E[X])^2\right]=E[X^2]-E[X]^2$$

Always: $E[aX+bY]=aE[X]+bE[Y]$. Scaling: $\mathrm{Var}(aX)=a^2\mathrm{Var}(X)$. In general:

$$\mathrm{Var}(X+Y)=\mathrm{Var}(X)+\mathrm{Var}(Y)+2\mathrm{Cov}(X,Y)$$

For independent quantities the covariance is 0. An estimate is called **unbiased** if its expected value is the true value.

## Worked example

A die: $E[X]=3.5$, $E[X^2]=91/6=15.17$, $\mathrm{Var}=15.17-12.25=2.92$. Two dice: mean 7, variance 5.83, standard deviation $\sqrt{5.83}=2.42$, not $2\cdot1.71=3.42$.

## In our project

- The **He** and **Xavier** rules follow from adding variances, see [Weight initialization](49-weight-initialization.md).
- **Dropout** divides by $1-q$ so that the expected signal stays the same, see [Dropout](64-dropout.md).
- A **mini-batch** slope is an unbiased estimate of the full slope, see [Mini-batches and epochs](45-mini-batches.md).
- The error splits into bias, variance and noise with exactly these rules, see [Overfitting, bias and variance](61-bias-and-variance.md).

## Common trap

$E[X^2]$ is not $E[X]^2$. The difference is the variance. In the same way $E[\log X]$ is not $\log E[X]$.

## Check yourself

What are the mean and variance of a Bernoulli variable with $p=0.44$?
<details><summary>Answer</summary>

0.44 and $0.44\cdot0.56=0.246$.
</details>

---

← [Conditional probability and independence](09-conditional-probability-and-independence.md) · [All lessons](../README.md) · [The law of large numbers](11-law-of-large-numbers.md) →
