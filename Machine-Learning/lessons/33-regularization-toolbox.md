# 33. The regularization toolbox

> Many brakes, one purpose: prefer the simpler explanation.

**The story behind it:** [The network that memorized noise](../history/33-regularization-toolbox.md)  
**The maths behind it:** [Weight decay and the L2 penalty](../../Math/lessons/63-weight-decay.md) · [Dropout](../../Math/lessons/64-dropout.md) · [Early stopping](../../Math/lessons/65-early-stopping.md) · [Shrinkage](../../Math/lessons/57-shrinkage.md)

## Intuition

A gardener has several ways to keep a hedge in shape: a wire frame, regular cutting, less fertilizer, or simply stopping in time. Each prevents wild growth. All together at full strength leave a bare stump.

![The regularization toolbox: Every real brake repairs the accuracy. All four together have the best accuracy and the worst log loss.](../images/33-regularization-toolbox.png)

*What to see: Every real brake repairs the accuracy. All four together have the best accuracy and the worst log loss.*

## How it works

Some brakes are written into the model (**explicit**), others arise from the way we train (**implicit**).

| | Network | Boosting |
|---|---|---|
| **Explicit** | weight decay, dropout, size | leaf penalty, leaves per tree, rows per leaf, feature subsets |
| **Implicit** | early stopping, falling learning rate, small batches | number of trees, shrinkage, binning |

## In our project

A large network with one brake at a time (5-fold cross-validation):

| Brake | Log loss, clean | Accuracy, 10 % wrong labels |
|---|---|---|
| none | 0.043 | 97.6 % |
| weight decay 1.0 | 0.032 | 99.3 % |
| dropout 0.3 | 0.043 | 99.2 % |
| cosine schedule | 0.045 | 98.2 % |
| early stopping | 0.030 | 99.2 % |
| all four | 0.028 | 99.3 % |

With clean labels the differences are within the error bars. With wrong labels every real brake helps clearly.

**Early stopping** alone was as good as or better than every single explicit brake, and it even saves time.

## A sensible order

1. More or cleaner data. 2. Early stopping. 3. Dropout or weight decay. 4. A smaller model.

## Common trap

Switching everything on at once. Then you do not know what helps, and the model easily becomes too timid.

## Check yourself

Is adding more training data also regularization?
<details><summary>Answer</summary>

It has the same effect: coincidences average out. But it is not a preference for simple models, so usually one does not call it that.
</details>

---

← [Underfitting](32-underfitting.md) · [All lessons](../README.md) · [Overconfidence](34-overconfidence.md) →
