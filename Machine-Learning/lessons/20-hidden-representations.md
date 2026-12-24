# 20. Hidden representations

> Inside the network the data are rearranged until a straight cut is enough.

**The story behind it:** [Family trees, cats and queens](../history/20-hidden-representations.md)  
**The maths behind it:** [Vectors, dot products and matrices](../../Math/lessons/19-vectors-and-matrices.md)

## Intuition

Red and blue threads are tangled on a table. You cannot separate them with one straight cut. So you pull and fold the cloth until all red threads lie on the left and all blue ones on the right. *Then* one cut is enough.

The hidden layers are the folding. The last layer is the cut, and it is nothing but a logistic regression.

![Hidden representations: The same 900 rows before and inside the network. After training the dark and the light dots lie in different places, and a straight cut is enough.](../images/20-hidden-representations.png)

*What to see: The same 900 rows before and inside the network. After training the dark and the light dots lie in different places, and a straight cut is enough.*

## How it works

Send a row through the network and stop before the last layer. You get 64 numbers, its **representation**. Rows that the network treats alike lie close together there. To look at 64 dimensions we project them onto the two directions with the largest spread (a *principal component analysis*).

## In our project

*Extra experiment (not in the notebook):* we trained a logistic regression on three versions of the same rows and tested it on the 3,115 rows.

| Input of the logistic regression | Accuracy |
|---|---|
| the 8 original inputs | 91.8 % |
| 64 outputs of an **untrained** network | 98.6 % |
| 64 outputs of our **trained** network | 99.4 % |

The picture shows how the classes separate. The middle line is a surprise: even *random* folds help a lot, because there are simply more directions in which to cut. Training then finds the right folds.

## When it is useful

Representations can be reused. A network trained on millions of pictures provides good clues for a new task with few examples. This is called *transfer learning*.

## Common trap

Reading too much into a two-dimensional picture. It shows a shadow of 64 dimensions. Groups that overlap in the picture may be separate in reality.

## Check yourself

Why is the last layer called "a logistic regression"?
<details><summary>Answer</summary>

It calculates a weighted sum plus a bias and applies the sigmoid. This is exactly the formula of logistic regression, only with learned inputs.
</details>

---

← [The multilayer perceptron (MLP)](19-multilayer-perceptron.md) · [All lessons](../README.md) · [The training loop](21-training-loop.md) →
