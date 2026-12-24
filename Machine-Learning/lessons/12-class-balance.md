# 12. Class balance

> If one class is rare, a lazy model looks brilliant. Check the shares first.

**The story behind it:** [A few dark spots on an X-ray](../history/12-class-balance.md)  
**The maths behind it:** [Baselines and the class share](../../Math/lessons/40-baselines-and-class-share.md) · [Random sampling and stratification](../../Math/lessons/29-sampling-and-stratification.md)

## Intuition

A smoke detector that never rings is right on 9,999 of 10,000 days. On the one day that matters it fails.

With rare classes the usual score rewards ignoring them. In the picture the same useless model gets 56 % on balanced data and 99 % on unbalanced data.

![Class balance: A model that always says "Good" looks bad on our data and brilliant on rare alarms. In both cases it finds none of the bad rows.](../images/12-class-balance.png)

*What to see: A model that always says "Good" looks bad on our data and brilliant on rare alarms. In both cases it finds none of the bad rows.*

## How it works

| Share of the rare class | What to do |
|---|---|
| 30 to 50 % | nothing special |
| 5 to 30 % | report recall and precision, split with stratification |
| below 5 % | also think about thresholds, weights, more examples of the rare class |

Often the best remedy is simple: train normally, get honest probabilities, and choose the **threshold** by cost, see [Decision threshold and costs](../../Math/lessons/71-decision-threshold.md).

## In our project

43.7 % `Bad`. That is balanced enough. We did not re-weight anything and only used `stratify=` so that every part keeps the same share. In each fruit the share differs: bananas 32 %, oranges 47 %.

## When to be careful

In a real storage room perhaps 1 % of the readings would be `Bad`. Our balance is a property of the *file*, not of the world. Accuracy, precision and the probabilities would change with it.

## Common trap

Creating artificial copies of the rare class **before** splitting. Then copies land in the test set, see [Duplicate rows](11-duplicate-rows.md). Balance only the training part.

A second trap: weights and resampling distort the probabilities. A model trained on 50:50 says "50 %" for something that happens in 1 % of the cases.

## Check yourself

1 % of transactions are fraud. A model has 99 % accuracy. Good?
<details><summary>Answer</summary>

It may be worthless. "Never fraud" also reaches 99 %. Ask for recall and precision.
</details>

---

← [Duplicate rows](11-duplicate-rows.md) · [All lessons](../README.md) · [Feature engineering](13-feature-engineering.md) →
