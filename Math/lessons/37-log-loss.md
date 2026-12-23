# 37. Log loss (binary cross-entropy)

> You pay for being wrong, and you pay a lot for being confidently wrong.

**The story behind it:** [Weather, horses and honest experts](../history/37-log-loss.md)

## Intuition

A quiz in which you bet your confidence. Say "90 % sure" and be right: a tiny cost. Be wrong: a painful one. Say "99.9 % sure" and be wrong: a disaster. Say "50 %": you never win much and never lose much.

What is the best strategy? **To be honest.** If you exaggerate, the rare disasters eat up the gains. If you are too modest, you pay a little every time. This property makes log loss a *proper* scoring rule.

The picture shows the cost when the truth is Bad. The curve is flat near 1 and shoots up towards 0.

![Log loss (binary cross-entropy): Being sure and wrong is punished without limit. On average the cheapest thing you can say is the true probability.](../images/37-log-loss.png)

*What to see: Being sure and wrong is punished without limit. On average the cheapest thing you can say is the true probability.*

## The maths

$$L=-\frac1n\sum_{i=1}^n\left[y_i\log p_i+(1-y_i)\log(1-p_i)\right]$$

For each row only one of the two terms is active.

**Why honesty wins.** If the true probability is $q$, the expected cost of saying $p$ is $-q\log p-(1-q)\log(1-p)$. The derivative is $-\frac qp+\frac{1-q}{1-p}$, which is zero exactly at $p=q$.

**The elegant gradient.** With $p=\sigma(z)$:

$$\frac{\partial\ell}{\partial z}=p-y,\qquad\frac{\partial^2\ell}{\partial z^2}=p(1-p)$$

## Worked example

Truth Bad. Prediction 0.9 costs $-\log0.9=0.105$. Prediction 0.5 costs 0.693. Prediction 0.01 costs 4.605, as much as 44 predictions of 0.9.

## In our project

We select all models by log loss. Accuracy is nearly the same for all good candidates and cannot separate them. Results on the large test: logistic regression 0.267, MLP 0.025, boosting 0.019. The gradient $p-y$ trains both the network and the trees.

## Common trap

A few confident mistakes dominate the average. That is why the ranking of MLP and boosting by log loss differs between our two test sets, and why both bootstrap intervals for log loss include zero.

## Check yourself

What is the log loss of a model that always says 0.5?
<details><summary>Answer</summary>

$\log2\approx0.693$, whatever the labels are.
</details>

---

← [Entropy and KL divergence](36-entropy-and-kl-divergence.md) · [All lessons](../README.md) · [Proper scoring rules](38-proper-scoring-rules.md) →
