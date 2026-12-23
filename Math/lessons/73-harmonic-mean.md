# 73. The harmonic mean

> The right average for rates. It stays close to the smaller value, and that is why F1 uses it.

**The story behind it:** [The sound of a string](../history/73-harmonic-mean.md)

## Intuition

You drive to a lake at 30 km/h and back at 60 km/h. Your average speed is not 45 but **40** km/h, because you spend twice as long on the slow part. The slow half weighs more.

The harmonic mean always has this character: it leans towards the smaller value. For a model that must be good in **both** precision and recall, this is what we want. One brilliant value cannot hide a terrible one. The picture compares the three classical averages.

![The harmonic mean: With precision 1 and recall 0.1 the ordinary mean says 0.55, the harmonic mean 0.18. It works like the average speed: the slow part weighs more.](../images/73-harmonic-mean.png)

*What to see: With precision 1 and recall 0.1 the ordinary mean says 0.55, the harmonic mean 0.18. It works like the average speed: the slow part weighs more.*

## The maths

$$H=\frac{2}{\frac1a+\frac1b}=\frac{2ab}{a+b},\qquad G=\sqrt{ab},\qquad A=\frac{a+b}{2}$$

Always $H\le G\le A$, with equality only for $a=b$. With precision and recall:

$$F_1=\frac{2PR}{P+R}=\frac{2TP}{2TP+FP+FN}$$

The second form shows the meaning: the hits are compared with the hits plus the *average* number of the two kinds of mistakes.

## Worked example

$P=1$, $R=0.1$. Arithmetic mean: 0.55, sounds acceptable. Harmonic mean: $0.2/1.1=0.18$. The model misses nine of ten cases, and F1 says so.

## In our project

Boosting on the large test: $P=0.9938$, $R=0.9970$, $F_1=0.9954$. If both values are close together, all three averages are nearly the same, and the choice does not matter. For the network $F_1=0.9925$, for logistic regression 0.909.

## Common trap

Averaging rates with the ordinary mean. For speeds over equal *distances*, prices per litre for equal *amounts of money*, or work rates, the harmonic mean is right.

## Check yourself

What is the harmonic mean of 0 and 1?
<details><summary>Answer</summary>

0 (as a limit). One total failure cannot be made up for.
</details>

---

← [Confusion matrix, precision, recall and F1](72-confusion-matrix-and-f1.md) · [All lessons](../README.md) · [ROC curve and AUC](74-roc-and-auc.md) →
