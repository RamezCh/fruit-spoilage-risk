# 74. ROC curve and AUC

> How well does the model rank Bad above Good, whatever threshold you choose?

**The story behind it:** [Is it a bomber or a flock of geese?](../history/74-roc-and-auc.md)

## Intuition

Sort all rows by predicted risk. A perfect model has all Bad rows at the top. Now move a threshold from strict to loose. With every step you catch more Bad rows (good) and accuse more Good ones (bad). Draw one against the other and you get the **ROC curve**. A perfect model goes straight up and then right. A guessing model runs along the diagonal.

The **area under the curve** (AUC) has a wonderfully simple meaning. Pick one Bad and one Good row at random. AUC is the chance that the Bad one has the higher score.

![ROC curve and AUC: Each threshold gives one point on the curve. The area is the share of pairs in which the Bad row gets the higher score.](../images/74-roc-and-auc.png)

*What to see: Each threshold gives one point on the curve. The area is the share of pairs in which the Bad row gets the higher score.*

## The maths

$$TPR=\frac{TP}{TP+FN},\qquad FPR=\frac{FP}{FP+TN}$$

$$AUC=P\left(s(X^+)\gt s(X^-)\right)+\tfrac12P\left(s(X^+)=s(X^-)\right)$$

To calculate it, compare all pairs of one Bad and one Good row and count the wins, with half a point for a tie.

Only the **order** matters. Halve all scores or take their logarithm, and the AUC stays the same.

## Worked example

Bad rows have scores 0.9 and 0.4, Good rows 0.5, 0.3 and 0.1. Pairs: 0.9 beats all three. 0.4 beats 0.3 and 0.1 but loses to 0.5. That is 5 wins of 6: $AUC=0.83$.

## In our project

On the large test: logistic regression 0.952, boosting 0.9992, MLP 0.9994. It is the only measure on which the MLP is slightly ahead there. The difference is far too small to mean anything.

## Common trap

Thinking that a high AUC means good probabilities. A model that says 0.51 for every Bad and 0.49 for every Good row has a perfect AUC of 1. For honesty you need [Calibration and ECE](76-calibration.md).

## Check yourself

A model has an AUC of 0.1. Is it useless?
<details><summary>Answer</summary>

No. Turn its answers around and you get 0.9. Only 0.5 contains no information.
</details>

---

← [The harmonic mean](73-harmonic-mean.md) · [All lessons](../README.md) · [Brier score](75-brier-score.md) →
