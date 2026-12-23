# 67. Learning curves

> Does the model need more data, or a better idea?

**The story behind it:** [Nonsense syllables and aeroplanes](../history/67-learning-curves.md)

## Intuition

A pianist practises. In the first weeks every hour helps. After ten years one more hour changes little. Plot skill against practice and you see where you are.

For models we plot the loss against the number of training rows, twice: on the training rows and on new ones. With few rows the training loss is low (easy to memorize) and the validation loss high. With more rows the two approach each other. The remaining **gap** and the **height** where they meet tell you what to do.

- Large gap: overfitting. More data will help.
- Small gap, high loss: underfitting. More data will *not* help. You need a more flexible model.

![Learning curves: For logistic regression both lines meet high up, so more data will not help. For the other two the loss on new rows still falls.](../images/67-learning-curves.png)

*What to see: For logistic regression both lines meet high up, so more data will not help. For the other two the loss on new rows still falls.*

## The maths

In many situations the validation loss follows roughly

$$L(n)\approx L_\infty+\frac{c}{n^\alpha}$$

$L_\infty$ is the best this method can ever reach, $\alpha$ is often between 0.5 and 1. The gain from doubling the data is $c n^{-\alpha}(1-2^{-\alpha})$: each doubling brings less than the one before.

## Worked example

$L_\infty=0.02$, $c=10$, $\alpha=1$. At 500 rows: 0.04. At 1,000: 0.03. At 2,000: 0.025. At 4,000: 0.0225. The last 2,000 rows bring a quarter of what the first doubling brought.

## In our project

MLP and boosting improve steeply until about 800 rows, then flatten. Going from 1,280 to 4,280 rows lowers the mean loss (boosting 0.020 to 0.017), but by less than the spread between folds. So 2,000 rows are enough here. Logistic regression is almost flat at 0.27: a textbook case of underfitting.

## Common trap

Reading too much into one bump. Our MLP seems *worse* at 1,280 rows than at 800. The error bars show that this is noise.

## Check yourself

Training loss 0.25, validation loss 0.26. The boss wants to buy more data. Your advice?
<details><summary>Answer</summary>

Save the money. The gap is tiny. Try a more flexible model or better inputs first.
</details>

---

← [Label noise](66-label-noise.md) · [All lessons](../README.md) · [Random search](68-random-search.md) →
