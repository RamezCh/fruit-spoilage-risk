# 71. Decision threshold and costs

> The model gives a probability. When to act is a second question, and the answer depends on what mistakes cost.

**The story behind it:** [Two kinds of mistakes](../history/71-decision-threshold.md)

## Intuition

There is a 30 % chance of rain. Do you take an umbrella? With a light umbrella and an expensive suit, yes. In old clothes, no. The probability is the same, the **decision** is not, because the costs are different.

A model should therefore give an honest probability, and somebody who knows the costs should set the threshold. The picture shows how the total cost changes with the threshold, and that 0.5 is only right if both mistakes are equally bad.

![Decision threshold and costs: With equal costs the best threshold is 0.5. If a miss is nine times as bad, it moves down to 0.1.](../images/71-decision-threshold.png)

*What to see: With equal costs the best threshold is 0.5. If a miss is nine times as bad, it moves down to 0.1.*

## The maths

A missed problem costs $c_{FN}$, a needless alarm $c_{FP}$. At probability $p$:

- **stay quiet:** expected cost $p\cdot c_{FN}$
- **raise the alarm:** expected cost $(1-p)\cdot c_{FP}$

The alarm is cheaper as soon as

$$p\gt t^{\ast}=\frac{c_{FP}}{c_{FP}+c_{FN}}$$

Only the **ratio** of the costs matters. The formula assumes that the probabilities are calibrated, see [Calibration and ECE](76-calibration.md).

## Worked example

Checking a room costs 20 euros, a spoiled batch 380 euros. $t^{\ast}=20/400=0.05$. Act from 5 % on.

## In our project

We use 0.5 for accuracy and F1, that is, equal costs. In practice a missed Bad is worse, so the threshold should be lower. For our two good models this would change little: about 99 % of their predictions are below 0.1 or above 0.9 anyway.

## Common trap

Changing the class weights in training *and* the threshold afterwards. Then the costs are counted twice. Train with honest probabilities and move only the threshold.

## Check yourself

A false alarm is as bad as nine misses. Where is the threshold?
<details><summary>Answer</summary>

$9/(9+1)=0.9$. You act only if you are very sure.
</details>

---

← [Accuracy and error rate](70-accuracy-and-error-rate.md) · [All lessons](../README.md) · [Confusion matrix, precision, recall and F1](72-confusion-matrix-and-f1.md) →
