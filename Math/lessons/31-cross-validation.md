# 31. Cross-validation

> Let every part of the data be the mock exam once, then average.

**The story behind it:** [An idea so obvious that nobody claimed it](../history/31-cross-validation.md)

## Intuition

One mock exam can be lucky or unlucky. So cut the data into five parts. Train on four, check on the fifth. Repeat until each part has been the check once. You get five scores instead of one: their average is steadier, and their spread shows how much chance is involved. No row is wasted, since each is used for training *and* for checking, but never at the same time.

![Cross-validation: The dark box moves through the data. Five rounds give five scores, and so also a spread.](../images/31-cross-validation.png)

*What to see: The dark box moves through the data. Five rounds give five scores, and so also a spread.*

## The maths

With folds $V_1,\dots,V_K$ and models $\hat f^{(-k)}$ trained without fold $k$:

$$\mathrm{CV}=\frac1K\sum_{k=1}^K\frac{1}{|V_k|}\sum_{i\in V_k}\ell\left(y_i,\hat f^{(-k)}(x_i)\right)$$

**Choosing $K$.** Small $K$: less training data per model, so the score is slightly pessimistic. Large $K$: more computing. $K=n$ is called leave-one-out. $K=5$ or 10 is a good compromise.

The five models share most of their training rows, so the scores are not independent. The usual $s/\sqrt K$ is therefore only a rough standard error.

## Worked example

1,600 rows, $K=5$: each model trains on 1,280 and is checked on 320. A search with 24 configurations needs $24\cdot5=120$ trainings per method.

## In our project

All models use the **same** five stratified folds. So when two models are compared, both had the same easy and the same hard folds. Early stopping uses a separate 15 % of the training part. Otherwise the validation fold would help to decide when to stop, and its score would be too good.

## Common trap

Preparing the data *before* cutting the folds, for example by scaling with the mean of all rows. The knowledge of the check fold then leaks in, see [Duplicates and data leakage](32-data-leakage.md).

## Check yourself

After cross-validation you have five models. Which one do you use in the end?
<details><summary>Answer</summary>

None of them. Cross-validation chooses the recipe. The final model is trained with that recipe on all development rows.
</details>

---

← [Training, validation and test data](30-train-validation-test.md) · [All lessons](../README.md) · [Duplicates and data leakage](32-data-leakage.md) →
