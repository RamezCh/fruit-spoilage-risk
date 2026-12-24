# 32. Underfitting

> The model is too simple, or too tightly reined, to grasp the pattern. More data will not help.

**The story behind it:** [Lord Kelvin's young earth](../history/32-underfitting.md)  
**The maths behind it:** [Overfitting, bias and variance](../../Math/lessons/61-bias-and-variance.md) · [Learning curves](../../Math/lessons/67-learning-curves.md)

## Intuition

Somebody describes every journey with "it was nice". It is never completely wrong and never says anything. No matter how many journeys you add, the description does not improve.

![Underfitting: More rows hardly help the straight line, and its mistakes hit the same fruit again and again. The table on the right helps with the diagnosis.](../images/32-underfitting.png)

*What to see: More rows hardly help the straight line, and its mistakes hit the same fruit again and again. The table on the right helps with the diagnosis.*

## How it works

Signs:

- Training **and** validation are equally bad.
- More data changes nothing.
- The mistakes have a **pattern**: always the same group is wrong.

Causes: a model that is too simple, missing features, too much regularization, or training that is too short.

| Training | Validation | Diagnosis |
|---|---|---|
| bad | bad | underfitting |
| good | bad | overfitting |
| good | good | done |
| bad | good | check for a mistake or noisy training labels |

## In our project

**Logistic regression** stays at 92 %. From 400 to 4,280 rows it hardly improves, and there is almost no gap. A third of the bananas is wrong, a clear pattern.

A second, milder case: with wrong labels, *all four* brakes together gave the highest accuracy but the **worst** log loss (0.148). The network had become too cautious.

The last line of the table also occurred: with 10 % wrong training labels the training loss was *higher* than the validation loss.

## Common trap

Answering bad results with more data by reflex. Draw the learning curve first, see [How much data is enough?](38-how-much-data.md).

## Check yourself

You double the dropout and both losses rise. What do you do?
<details><summary>Answer</summary>

Less dropout. The model was not suffering from overfitting but is now being held back.
</details>

---

← [Overfitting](31-overfitting.md) · [All lessons](../README.md) · [The regularization toolbox](33-regularization-toolbox.md) →
