# 34. Odds, logit and sigmoid

> The sigmoid squeezes any score into a probability. The logit stretches it back.

**The story behind it:** [A Belgian, a forgotten curve and a pair of poison doses](../history/34-sigmoid-and-logit.md)

## Intuition

A model adds up evidence and gets a score that can be any number. A probability must lie between 0 and 1. We need a translator.

Think of a tug of war. With equal teams (score 0) the chance is 50 %. One more person on your side helps a lot when the teams are balanced, but hardly at all when you are already winning 20 to 3. So the curve is steep in the middle and flat at both ends: an **S**.

The way there is through **odds**. A probability of 0.8 means odds of 4 to 1. Odds run from 0 to infinity. Their logarithm runs from minus to plus infinity. That is the logit, and it is the natural scale for adding evidence.

![Odds, logit and sigmoid: The S-curve squeezes any score between 0 and 1. It is steepest in the middle, and the logit undoes it.](../images/34-sigmoid-and-logit.png)

*What to see: The S-curve squeezes any score between 0 and 1. It is steepest in the middle, and the logit undoes it.*

## The maths

$$\text{odds}=\frac{p}{1-p},\qquad z=\log\frac{p}{1-p},\qquad p=\sigma(z)=\frac{1}{1+e^{-z}}$$

Solve the middle equation for $p$ and you get the right one. Two handy facts:

$$\sigma(-z)=1-\sigma(z),\qquad \sigma'(z)=\sigma(z)\left(1-\sigma(z)\right)$$

The slope is largest at $z=0$, where it is $1/4$. Adding 1 to $z$ multiplies the odds by $e\approx2.72$, wherever you start.

## Worked example

| score z | odds | probability |
|---|---|---|
| −2 | 0.14 | 0.12 |
| 0 | 1 | 0.50 |
| 2 | 7.39 | 0.88 |
| 4 | 54.6 | 0.98 |

## In our project

Logistic regression, the MLP and boosting all produce a score $z$ and use the same sigmoid. They differ only in **how they build $z$**: a weighted sum, a network, or a sum of trees.

## Common trap

Very large scores look like certainty. $z=10$ means 99.995 %. An overfitted network happily produces such scores, also when it is wrong, see [Calibration and ECE](76-calibration.md).

## Check yourself

The score goes from 0 to 2, then from 2 to 4. Which step changes the probability more?
<details><summary>Answer</summary>

The first: from 0.50 to 0.88. The second only reaches 0.98. On the odds scale both steps multiply by the same factor.
</details>

---

← [Interactions](33-interactions.md) · [All lessons](../README.md) · [Maximum likelihood](35-maximum-likelihood.md) →
