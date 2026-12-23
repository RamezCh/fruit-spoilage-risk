# 38. Proper scoring rules

> A fair way of giving points: nobody can gain by saying something other than what they believe.

**The story behind it:** [How to make forecasters honest](../history/38-proper-scoring-rules.md)

## Intuition

A weather forecaster believes in 70 % rain. If your point system rewards bold answers, she will say 100 %. If it rewards caution, she will say 50 %. In both cases you learn nothing about what she really thinks.

A **proper** scoring rule is built so that the honest answer gives the best result on average. The picture compares three rules for a true probability of 0.7. Two have their best point exactly at 0.7. The third one, which sounds harmless, pushes everybody to an extreme.

![Proper scoring rules: The first two rules have their lowest point exactly at the truth. The third one rewards the exaggeration "100 %".](../images/38-proper-scoring-rules.png)

*What to see: The first two rules have their lowest point exactly at the truth. The third one rewards the exaggeration "100 %".*

## The maths

Let $q$ be the true probability and $S(p,y)$ the penalty for saying $p$. The rule is proper if the expected penalty

$$qS(p,1)+(1-q)S(p,0)$$

is smallest at $p=q$, and *strictly* proper if it is smallest only there.

- **Log loss:** the derivative $-\frac qp+\frac{1-q}{1-p}$ is 0 exactly at $p=q$.
- **Brier:** the derivative $-2q(1-p)+2(1-q)p=2(p-q)$ is 0 exactly at $p=q$.
- **Absolute error** $|p-y|$: the expected value is $q(1-p)+(1-q)p$, a straight line in $p$. Its best point is always 0 or 1. **Not proper.**

## Worked example

$q=0.7$, absolute error. Honest: $0.7\cdot0.3+0.3\cdot0.7=0.42$. Saying 1: $0.3$. The liar wins.

## In our project

We train and select with log loss and report the Brier score as well, both strictly proper. Accuracy is proper, but not strictly: it cannot tell 0.51 from 0.99. That is why it was not enough to choose between our models.

## Common trap

ECE is not a proper scoring rule. A model that always says the class share has an ECE of about 0 and is useless. Never optimize ECE alone, see [Calibration and ECE](76-calibration.md).

## Check yourself

Is "one point if the more probable class is right" strictly proper?
<details><summary>Answer</summary>

No. That is accuracy. For $q=0.7$ any answer above 0.5 gets the same expected score.
</details>

---

← [Log loss (binary cross-entropy)](37-log-loss.md) · [All lessons](../README.md) · [Logistic regression](39-logistic-regression.md) →
