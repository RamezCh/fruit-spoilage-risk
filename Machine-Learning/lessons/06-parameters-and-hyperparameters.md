# 6. Parameters and hyperparameters

> What the model learns by itself, and what you have to decide beforehand.

**The story behind it:** [The knobs above the knobs](../history/06-parameters-and-hyperparameters.md)  
**The maths behind it:** [Random search](../../Math/lessons/68-random-search.md)

## Intuition

Baking bread: the dough decides by itself how it rises. But you set the oven temperature and the time *before* baking. The first are **parameters**, the second **hyperparameters**.

You cannot learn the hyperparameters from the training data in the same way. If the training loss could choose, it would always take the largest network without any brakes, because this fits the training data best.

![Parameters and hyperparameters: Six knobs are set by us. The thousands of small squares are set by training.](../images/06-parameters-and-hyperparameters.png)

*What to see: Six knobs are set by us. The thousands of small squares are set by training.*

## How it works

| | Parameters | Hyperparameters |
|---|---|---|
| Set by | training | you, or a search |
| Chosen on | training data | validation data |
| Network | weights and biases | layers, learning rate, dropout |
| Boosting | cuts and leaf values | leaves per tree, shrinkage |

## In our project

The final network has **4,801** parameters: $8\cdot64+64=576$ in the first layer, $64\cdot64+64=4160$ in the second, $64+1=65$ in the last. It has six hyperparameters that we searched: layers, learning rate, weight decay, dropout, batch size, schedule.

For boosting we searched five. The number of trees is decided by early stopping.

## When it matters

Some knobs matter much, others hardly at all. In our search no single knob of the network had a visible effect, while boosting was clearly hurt by too few leaves (3).

## Common trap

Forgetting the *silent* hyperparameters: library defaults, the number of epochs, how missing values are filled. You chose them too, even if you did not look.

## Check yourself

Is the random seed a hyperparameter?
<details><summary>Answer</summary>

It is a setting, but not one you should tune. Picking the best seed is picking luck, see [Repeated runs and seeds](42-repeated-runs.md).
</details>

---

← [Training and prediction](05-training-and-prediction.md) · [All lessons](../README.md) · [The workflow of a project](07-project-workflow.md) →
