# 75. Brier score

> The squared distance between what you said and what happened.

**The story behind it:** [The weatherman who wanted honest forecasts](../history/75-brier-score.md)

## Intuition

Say "80 % rain". It rains, which counts as 100 %. You were 20 points away. Square the distance: 0.04. It stays dry, and you were 80 points away: 0.64. Average over many days. Small is good.

It is like throwing darts at a target that is either at 0 or at 1. Compared with the [Log loss (binary cross-entropy)](37-log-loss.md) it is a mild judge. The worst possible mistake costs 1. In log loss it costs infinity.

![Brier score: The red bars are the distances that get squared. Brier is mild and log loss is strict, but both reward honesty.](../images/75-brier-score.png)

*What to see: The red bars are the distances that get squared. Brier is mild and log loss is strict, but both reward honesty.*

## The maths

$$BS=\frac1n\sum_{i=1}^n(p_i-y_i)^2$$

**Honesty pays here too.** If the true probability is $q$, the expected score is

$$q(1-p)^2+(1-q)p^2=(p-q)^2+q(1-q)$$

The first part is zero exactly for $p=q$. The second is the randomness of the world, which nobody can remove. So the Brier score is a *proper* score as well.

**Reference values.** Always saying 0.5 gives 0.25. Always saying the class share $\pi$ gives $\pi(1-\pi)$.

## Worked example

Three rows: $p=0.9,y=1$; $p=0.2,y=0$; $p=0.6,y=0$. $BS=(0.01+0.04+0.36)/3=0.137$. The third row causes most of it.

## In our project

Class share 0.437, so the reference is $0.437\cdot0.563=0.246$. Results on the large test: logistic regression 0.075, MLP 0.0049, boosting 0.0034. Since single disasters cannot dominate, the Brier score is steadier than log loss. It prefers boosting on both of our test sets, while log loss changes its mind.

## Common trap

A small Brier score with a rare event. If 1 % of cases are Bad, always saying 1 % gives 0.0099, which looks superb and helps nobody. Compare with the reference.

## Check yourself

Can a model with 100 % accuracy have a Brier score above 0?
<details><summary>Answer</summary>

Yes. With $p=0.6$ for every Bad and $0.4$ for every Good row all decisions are right, but the score is 0.16.
</details>

---

← [ROC curve and AUC](74-roc-and-auc.md) · [All lessons](../README.md) · [Calibration and ECE](76-calibration.md) →
