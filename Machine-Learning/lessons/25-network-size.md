# 25. Network size and capacity

> Too small cannot express the rule. Larger costs time and needs brakes.

**The story behind it:** [With four parameters I can fit an elephant](../history/25-network-size.md)  
**The maths behind it:** [Overfitting, bias and variance](../../Math/lessons/61-bias-and-variance.md) · [Neurons, layers and the MLP](../../Math/lessons/41-neurons-and-layers.md)

## Intuition

With three straight sticks you can enclose a triangle, not a circle. With thirty you get close to a circle. But thirty sticks can also be laid around every single pebble.

**Capacity** is what a model *can* express. What it really learns also depends on the data and on the brakes.

![Network size and capacity: From eight units on the accuracy stands still. Only the gap between training rows and new rows goes on growing.](../images/25-network-size.png)

*What to see: From eight units on the accuracy stands still. Only the gap between training rows and new rows goes on growing.*

## How it works

- **Width:** more units per layer, more bends.
- **Depth:** more layers, bends of bends.

The rule of thumb for practice: choose the network a little **larger** than necessary and slow it down with early stopping and dropout. A network that is too small cannot be repaired by any trick.

## In our project

*Extra experiment (not in the notebook):* one hidden layer with 1 to 128 units, 200 epochs, 5-fold cross-validation.

| Units | Weights | Train accuracy | Validation accuracy | Validation log loss |
|---|---|---|---|---|
| 1 | 11 | 92.4 % | 92.2 % | 0.239 |
| 2 | 21 | 94.5 % | 95.3 % | 0.128 |
| 4 | 41 | 99.3 % | 99.0 % | 0.054 |
| 8 | 81 | 99.7 % | 99.5 % | 0.026 |
| 64 | 641 | 99.9 % | 99.7 % | 0.027 |
| 128 | 1,281 | 99.9 % | 99.6 % | 0.031 |

**Eight units are enough.** With one unit the network is a logistic regression. Beyond eight, the accuracy hardly changes, and the loss even rises slightly again.

In the search architectures from one layer of 32 to three layers were allowed. (64, 64) won, but the choice made no visible difference. The table explains why.

## Common trap

Counting weights as a measure of overfitting. 1,281 weights for 1,280 rows did not end in disaster here. How long and how one trains counts at least as much.

## Check yourself

Training and validation accuracy are both 92 %. Larger or smaller?
<details><summary>Answer</summary>

Larger, or better features. No gap and bad on both sides means underfitting, see [Underfitting](32-underfitting.md).
</details>

---

← [Choosing an optimizer](24-choosing-an-optimizer.md) · [All lessons](../README.md) · [Training mode and evaluation mode](26-training-and-evaluation-mode.md) →
