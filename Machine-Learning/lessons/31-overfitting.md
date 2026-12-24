# 31. Overfitting

> Learning the homework by heart instead of the subject.

**The story behind it:** [When Google caught the flu](../history/31-overfitting.md)  
**The maths behind it:** [Overfitting, bias and variance](../../Math/lessons/61-bias-and-variance.md) · [Risk and generalization](../../Math/lessons/60-risk-and-generalization.md)

## Intuition

Two students prepare for an exam. One learns the method, the other learns all old questions with their answers. In the homework the second one is even better. In the exam, with new questions, he is lost.

A model overfits when it learns details that exist only in the training rows: accidents, errors, coincidences.

![Overfitting: On the left the two losses part at the green line. On the right the curve begins to run after every single dot.](../images/31-overfitting.gif)

*What to see: On the left the two losses part at the green line. On the right the curve begins to run after every single dot.*

## How it works

You recognise it by the **gap**: the training loss keeps falling while the validation loss stands still or rises. In the picture it is the moment when the two curves part.

It is favoured by large models, few rows, long training and wrong labels.

## In our project

We forced it, with a network of 128-128 units, 300 epochs and no brakes:

- The training loss falls to 0.00001.
- The validation loss is lowest after 10 to 15 epochs and then rises.
- The accuracy nevertheless stays at 99.4 %.

So the network did not lose its judgement but its modesty, see [Overconfidence](34-overconfidence.md). With 10 % wrong labels it does lose its judgement: accuracy falls to 97.6 %, because it learns the errors by heart.

## What helps

More data, a simpler model, stopping early, dropout, weight decay. See [The regularization toolbox](33-regularization-toolbox.md).

## Common trap

Confusing a gap with a problem. A small training loss is not a mistake in itself. Only the validation loss decides. If both still fall, continue.

## Check yourself

Training accuracy 100 %, validation accuracy 99.5 %. Overfitting?
<details><summary>Answer</summary>

There is a gap, but the result on new rows is excellent. It becomes a problem only if a simpler or shorter trained model would do better on the validation rows.
</details>

---

← [Trees and networks on tables](30-trees-and-networks-on-tables.md) · [All lessons](../README.md) · [Underfitting](32-underfitting.md) →
