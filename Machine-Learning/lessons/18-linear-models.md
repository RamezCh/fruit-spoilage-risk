# 18. Linear models

> Weigh each clue, add everything up, decide. One straight border, easy to read.

**The story behind it:** [The robust beauty of improper models](../history/18-linear-models.md)  
**The maths behind it:** [Logistic regression](../../Math/lessons/39-logistic-regression.md) · [Odds, logit and sigmoid](../../Math/lessons/34-sigmoid-and-logit.md)

## Intuition

A jury gives points: warm +2, humid +1, bright −1. The sum decides. Each clue has a fixed weight that does **not depend on the other clues**.

That is the strength and the limit. You can read off the influence of each clue. But the jury cannot say "low CO₂ is bad *for bananas* and good *for pineapples*".

![Linear models: Fixed points for each clue cannot say that low CO₂ is bad for bananas but not for pineapples. The bananas pay for it.](../images/18-linear-models.png)

*What to see: Fixed points for each clue cannot say that low CO₂ is bad for bananas but not for pineapples. The bananas pay for it.*

## How it works

$$z=w_1x_1+\dots+w_dx_d+b,\qquad p=\sigma(z)$$

All points with $z=0$ form a straight line, a plane, or its counterpart in more dimensions. This is the only border the model can draw.

## In our project

Nine numbers (8 weights and a bias) reach 91.8 %. The mistakes are revealing: **32.5 % of all bananas** are wrong and 11.1 % of the pineapples, but only 0.8 % of the oranges. The model found the common trend, and bananas run against it.

*Extra experiment (not in the notebook):* with one weight per sensor **and fruit** the same method reaches 99.0 %. The border is still straight, but in a larger space, and there it is allowed to tilt differently for each fruit.

## When to use it

Always as a first model. As the final model if it is good enough, if there is little data, or if decisions have to be explained.

## Common trap

Reading weights as importance without scaling. The weight of a column in ppm is small only because the numbers are large. Standardize first. If columns are correlated, single weights are hard to interpret in any case.

## Check yourself

Can a linear model learn "Bad if it is too cold *or* too warm"?
<details><summary>Answer</summary>

Not from the temperature alone. If you add temperature squared as a column, it can.
</details>

---

← [Baseline models](17-baseline-models.md) · [All lessons](../README.md) · [The multilayer perceptron (MLP)](19-multilayer-perceptron.md) →
