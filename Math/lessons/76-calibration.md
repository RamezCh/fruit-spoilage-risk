# 76. Calibration and ECE

> When the model says 70 %, it should happen 70 % of the time.

**The story behind it:** [Honest weathermen, overconfident doctors, overconfident networks](../history/76-calibration.md)

## Intuition

Collect all days on which the forecast said "70 % rain". Did it rain on about seven of ten? Then you can trust the number. If it rained on nine of ten, the forecaster is too timid. If on five of ten, too bold.

The **reliability diagram** does this for every level. Horizontally: what the model said. Vertically: what happened. Honest models lie on the diagonal.

Calibration is not the same as being good. Someone who says "44 % Bad" for every row is perfectly calibrated and knows nothing.

![Calibration and ECE: Dots on the line mean honest percentages. Logistic regression strays from it. Boosting is close where nearly all rows are, in the two large dots.](../images/76-calibration.png)

*What to see: Dots on the line mean honest percentages. Logistic regression strays from it. Boosting is close where nearly all rows are, in the two large dots.*

## The maths

$$P(Y=1\mid\hat p=p)=p\quad\text{for all }p$$

In practice we sort predictions into bins. With $n_b$ rows in bin $b$, mean prediction $\bar p_b$ and observed share $\bar y_b$:

$$ECE=\sum_b\frac{n_b}{n}\left|\bar y_b-\bar p_b\right|$$

**A common repair** is temperature scaling: $p=\sigma(z/T)$. A single number $T\gt1$, fitted on validation data, makes an overconfident model calmer. The order of the predictions, and so the AUC, stays the same.

## Worked example

Two bins. 90 rows with mean prediction 0.05 and share 0.03. 10 rows with mean prediction 0.8 and share 0.6. $ECE=0.9\cdot0.02+0.1\cdot0.2=0.038$.

## In our project

ECE on the large test: logistic regression 0.066, MLP 0.0046, boosting 0.0035. It sounds excellent, but about 99 % of the predictions are below 0.1 or above 0.9. In between each bin holds only a few rows and the error bars are huge. So: at the extremes we can trust the numbers. Whether a "60 %" is honest we **cannot tell**.

## Common trap

Reporting ECE without the number of rows per bin. The value also changes with the choice of bins.

## Check yourself

Why is logistic regression badly calibrated here, although it is trained with log loss?
<details><summary>Answer</summary>

A flat border cannot represent the true pattern. Its average is right, but at many levels it is too high or too low.
</details>

---

← [Brier score](75-brier-score.md) · [All lessons](../README.md) · [Temperature scaling](77-temperature-scaling.md) →
