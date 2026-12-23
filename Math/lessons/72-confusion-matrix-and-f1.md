# 72. Confusion matrix, precision, recall and F1

> There are two ways to be right and two ways to be wrong, and they do not cost the same.

**The story behind it:** [Search engines before the search engine](../history/72-confusion-matrix-and-f1.md)

## Intuition

A smoke alarm can be right in two ways: it rings when there is fire, and it is quiet when there is none. It can be wrong in two ways: it rings because of toast (**false alarm**), or it stays quiet while the house burns (**miss**). One number for "right" hides this difference.

- **Precision:** when it rings, how often is there a fire?
- **Recall:** when there is a fire, how often does it ring?

You can get perfect recall by ringing all the time. Then precision collapses. **F1** is high only if *both* are high.

![Confusion matrix, precision, recall and F1: Four boxes instead of one number. F1 is only high if both parts are. If a miss is nine times as bad, the alarm should start at 10 %.](../images/72-confusion-matrix-and-f1.png)

*What to see: Four boxes instead of one number. F1 is only high if both parts are. If a miss is nine times as bad, the alarm should start at 10 %.*

## The maths

With TP hits, FP false alarms, FN misses and TN correct silence:

$$\text{accuracy}=\frac{TP+TN}{n},\qquad P=\frac{TP}{TP+FP},\qquad R=\frac{TP}{TP+FN}$$

$$F_1=\frac{2PR}{P+R}=\frac{2TP}{2TP+FP+FN}$$

This is the **harmonic mean**. It is pulled towards the smaller value: for $P=1$, $R=0.1$ the ordinary mean is 0.55, F1 only 0.18.

**Where to put the threshold?** If a miss costs $c_{FN}$, a false alarm $c_{FP}$, and the probabilities are honest, raise the alarm when

$$p\gt\frac{c_{FP}}{c_{FP}+c_{FN}}$$

## Worked example

Boosting on 3,115 rows (average of ten runs): 1,356.9 hits, 8.5 false alarms, 4.1 misses. $P=0.9938$, $R=0.9970$, $F_1=0.9954$.

If a spoiled batch costs nine times as much as a needless check, the threshold is $1/(1+9)=0.1$ and not 0.5.

## In our project

The misses are the expensive mistakes. Logistic regression misses 77 of 1,361 risky rows, the MLP 10.3 and boosting 4.1. That is a stronger reason for boosting than 0.3 points of accuracy.

## Common trap

Trusting accuracy when one class is rare. If 1 % of the fruit is Bad, "always Good" is 99 % accurate and useless.

## Check yourself

What does F1 say about the rows that are correctly called Good?
<details><summary>Answer</summary>

Nothing. TN does not appear in the formula. F1 looks only at the class you care about.
</details>

---

← [Decision threshold and costs](71-decision-threshold.md) · [All lessons](../README.md) · [The harmonic mean](73-harmonic-mean.md) →
