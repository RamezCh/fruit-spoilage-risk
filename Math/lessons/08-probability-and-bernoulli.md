# 8. Probability and the Bernoulli distribution

> A coin with a chance p of landing on "Bad": the simplest random thing, and the basis of our whole model.

**The story behind it:** [An unfinished game and a posthumous book](../history/08-probability-and-bernoulli.md)

## Intuition

Imagine 100 identical storage situations. If the probability of Bad is 0.7, we expect about 70 of them to be Bad. Probability is a statement about many cases, even when we use it for one.

A **Bernoulli** variable is a coin toss with a possibly unfair coin: 1 with probability $p$, 0 otherwise. In our project each row is such a coin, and the model's task is to say **how unfair the coin is for these sensor values**. This is a *conditional* probability: the chance of Bad *given* what we know. In the picture, knowing the fruit and its reading changes the share of Bad dramatically.

![Probability and the Bernoulli distribution: The more we know about a row, the more the probability of Bad changes. The variance is largest for a fair coin.](../images/08-probability-and-bernoulli.png)

*What to see: The more we know about a row, the more the probability of Bad changes. The variance is largest for a fair coin.*

## The maths

$$P(Y=y)=p^y(1-p)^{1-y},\qquad y\in\lbrace 0,1\rbrace$$

The formula is a switch. For $y=1$ it gives $p$, for $y=0$ it gives $1-p$.

$$E[Y]=p,\qquad \mathrm{Var}(Y)=p(1-p)$$

The variance is largest at $p=0.5$, where we know least, and zero at 0 and 1.

**Conditional probability:** $P(A\mid B)=\dfrac{P(A\text{ and }B)}{P(B)}$. Restrict the world to $B$, then ask how much of it is $A$.

## Worked example

Among 102 development bananas at 24 °C, 78 are Bad. So $P(\text{Bad}\mid\text{banana},24)\approx78/102=0.76$. Over all bananas it is only 0.32.

## In our project

The model estimates $P(\text{Bad}\mid\text{fruit, temperature, humidity, light, CO₂})$. The switch formula above becomes the likelihood in [Maximum likelihood](35-maximum-likelihood.md) and then the training loss in [Log loss (binary cross-entropy)](37-log-loss.md).

## Common trap

$P(A\mid B)$ is not $P(B\mid A)$. "Most alarms are real" and "most real problems raise an alarm" are different statements. They are precision and recall, see [Confusion matrix, precision, recall and F1](72-confusion-matrix-and-f1.md).

## Check yourself

For which $p$ is one coin toss most uncertain?
<details><summary>Answer</summary>

For $p=0.5$, where the variance $p(1-p)=0.25$ is largest.
</details>

---

← [Ranks and monotone functions](07-ranks-and-monotone-functions.md) · [All lessons](../README.md) · [Conditional probability and independence](09-conditional-probability-and-independence.md) →
