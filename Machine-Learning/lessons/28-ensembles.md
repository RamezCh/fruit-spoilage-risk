# 28. Ensembles

> Many models that make different mistakes are better than one good one.

**The story behind it:** [The marquis and the majority](../history/28-ensembles.md)  
**The maths behind it:** [Averaging models and random features](../../Math/lessons/59-averaging-and-feature-subsampling.md)

## Intuition

You ask three friends for the way. If two say "left", you go left. This helps only if they know the town *independently*. If all three looked at the same wrong map, asking more people is useless.

![Ensembles: A majority gets better with more independent voters, but only if each one is better than a coin. Ten of our models together make fewer mistakes than one.](../images/28-ensembles.png)

*What to see: A majority gets better with more independent voters, but only if each one is better than a coin. Ten of our models together make fewer mistakes than one.*

## How it works

Three ways to combine models:

- **Side by side (bagging, random forest):** many independent models, then the average. Calms nervous models.
- **One after another (boosting):** each new model repairs the mistakes of the team so far. Makes weak models strong.
- **On top (stacking):** a second model learns whom to trust when.

## In our project

- Boosting is an ensemble: 69 small trees in our final model with seed 0.
- Our 10 seeds give ten finished models. If we average their probabilities, the mistakes on 3,115 rows fall from 20.5 to **18** for the network and from 12.6 to **8** for boosting.

We report the average of *single* models, because in practice one would normally train just one. The ensemble would be a cheap extra.

An observation from the seeds: only 32 rows were ever misclassified by one of the ten networks, and 11 of them by all ten. For these 11, averaging does not help. They need better data or another model.

## When to use it, and when not

Good if the last bit of accuracy counts. Bad if the model must be small, fast or explainable.

## Common trap

Choosing the ensemble weights on the test data. That is tuning, and belongs on the validation data.

## Check yourself

You combine a model of 99 % with one of 60 %. Better?
<details><summary>Answer</summary>

Usually not with equal weights. The weak one drags the strong one down, unless it is right precisely where the other one fails.
</details>

---

← [Trees as readable models](27-trees-as-explanations.md) · [All lessons](../README.md) · [Gradient boosting in practice](29-boosting-in-practice.md) →
