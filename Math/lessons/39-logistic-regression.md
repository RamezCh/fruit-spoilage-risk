# 39. Logistic regression

> Weigh the evidence, add it up, and turn the sum into a probability.

**The story behind it:** [From dying insects to every hospital](../history/39-logistic-regression.md)

## Intuition

A judge gives every piece of evidence a weight. Warm: plus 2 points. Dry air: minus 3. Add everything, and turn the total into a probability with the S-curve. The judge never says "warm matters *only if* it is a banana". Every piece counts the same in every case. That makes the method simple, fast and readable, and it is also its limit.

Geometrically the border between Good and Bad is a flat cut: a line in two dimensions, a plane in three. On one side the probability rises, on the other it falls.

![Logistic regression: The surface is a flat sheet bent into an S. Seen from above, its border is always a straight line.](../images/39-logistic-regression.png)

*What to see: The surface is a flat sheet bent into an S. Seen from above, its border is always a straight line.*

## The maths

$$p=\sigma(\mathbf w\cdot\mathbf x+b)$$

The border $p=0.5$ is where $\mathbf w\cdot\mathbf x+b=0$: a hyperplane with $\mathbf w$ at a right angle to it. The weights minimize the log loss. This loss is **convex**: a single bowl without false valleys, so every good optimizer finds the same answer. That is why our logistic regression has no error bar.

A weight has a direct meaning: if $x_j$ increases by 1, the odds are multiplied by $e^{w_j}$.

## Worked example

$\mathbf w=(1.5,-0.8)$, $b=0.2$, input $(1,2)$: $z=1.5-1.6+0.2=0.1$, so $p=\sigma(0.1)\approx0.525$. Nearly undecided.

## In our project

Nine parameters: 8 weights and an intercept. It reaches **91.8 %** on the large test. It is our reference: if a complicated model were not better, we would not need it. It misses 77 risky rows, boosting 4. Most of its mistakes are on bananas, whose pattern runs against the general trend ([Interactions](33-interactions.md)).

## Common trap

Despite its name it is a method for **classification**. "Regression" refers to the score $z$, which is fitted like in linear regression.

## Check yourself

Why does more training data hardly help it here?
<details><summary>Answer</summary>

Its border is always flat. It does not lack data but flexibility, see [Overfitting, bias and variance](61-bias-and-variance.md).
</details>

---

← [Proper scoring rules](38-proper-scoring-rules.md) · [All lessons](../README.md) · [Baselines and the class share](40-baselines-and-class-share.md) →
