# 35. Maximum likelihood

> Choose the explanation under which the data you saw are least surprising.

**The story behind it:** [The student who disliked his textbook](../history/35-maximum-likelihood.md)

## Intuition

You find a coin, toss it ten times and get seven heads. Which coin is it? A fair coin could do this, but a coin with 70 % heads would do it more often. A coin with 10 % heads would almost never do it. So you go through all possible coins and pick the one that makes *what actually happened* most likely. That is the whole principle.

In the picture the curve shows how well each coin explains the seven heads. Its peak is at 0.7. With 70 heads in 100 tosses the peak is at the same place but much sharper: more data, less doubt.

![Maximum likelihood: The coin with p = 0.7 explains the data best in both cases. More tosses make the peak sharper.](../images/35-maximum-likelihood.png)

*What to see: The coin with p = 0.7 explains the data best in both cases. More tosses make the peak sharper.*

## The maths

For independent rows the likelihood is a product:

$$\mathcal L(\theta)=\prod_{i=1}^n p_i^{y_i}(1-p_i)^{1-y_i}$$

Products of many small numbers are unpleasant, so we take the logarithm. It turns the product into a sum and does not move the peak:

$$\log\mathcal L(\theta)=\sum_{i=1}^n\left[y_i\log p_i+(1-y_i)\log(1-p_i)\right]$$

**For the coin** all $p_i=p$. With $k$ heads, setting the derivative $\frac kp-\frac{n-k}{1-p}$ to zero gives $\hat p=k/n$. The simplest guess is also the best one.

## Worked example

Seven heads in ten: likelihood $0.7^7\cdot0.3^3\approx0.00222$ for $p=0.7$, and $0.5^{10}\approx0.00098$ for the fair coin. The data are 2.3 times as likely under the first.

## In our project

Every row is a coin toss whose probability depends on the sensor values. Training searches for the weights, or trees, under which the 1,600 observed labels are most likely. The sum above with a minus sign and divided by $n$ is the [Log loss (binary cross-entropy)](37-log-loss.md). So "minimize the loss" and "maximize the likelihood" are the same thing.

## Common trap

Likelihood is not the probability that the hypothesis is true. It says how likely the data are *given* the hypothesis. For the reverse you need Bayes' rule and a prior.

## Check yourself

Three tosses, three heads. What is the maximum likelihood estimate, and why should you be careful?
<details><summary>Answer</summary>

$\hat p=1$: "always heads". With little data maximum likelihood overfits. Regularization is one cure, see [Weight decay and the L2 penalty](63-weight-decay.md).
</details>

---

← [Odds, logit and sigmoid](34-sigmoid-and-logit.md) · [All lessons](../README.md) · [Entropy and KL divergence](36-entropy-and-kl-divergence.md) →
