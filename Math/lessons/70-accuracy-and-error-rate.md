# 70. Accuracy and error rate

> The share of correct answers. Easy to understand, and easy to misunderstand.

**The story behind it:** [Counting right answers](../history/70-accuracy-and-error-rate.md)

## Intuition

100 questions, 92 right: accuracy 92 %, error rate 8 %. Nothing could be simpler. But the number hides three things: **which** mistakes were made, **how sure** the model was, and **how easy** the questions were.

Near 100 % accuracy also becomes insensitive. 99.3 and 99.6 look alike. If you turn it around and look at the mistakes, one model makes over 60 % more than the other. The picture shows the same results both ways.

![Accuracy and error rate: As accuracy everything looks fine. Counted as mistakes per seed the difference appears, and so does the overlap of the two methods.](../images/70-accuracy-and-error-rate.png)

*What to see: As accuracy everything looks fine. Counted as mistakes per seed the difference appears, and so does the overlap of the two methods.*

## The maths

$$\text{accuracy}=\frac1n\sum_{i=1}^n\mathbf 1[\hat y_i=y_i],\qquad\text{error rate}=1-\text{accuracy}$$

where $\mathbf 1[\cdot]$ is 1 if the statement is true and 0 if not. The prediction is $\hat y=1$ if $p\gt0.5$.

It is an average of zeros and ones. So everything about shares applies: the standard error is $\sqrt{e(1-e)/n}$, see [Standard error and the law of large numbers](79-standard-error.md).

## Worked example

3,115 rows, 256 mistakes: error $256/3115=8.2$ %, accuracy 91.8 %. With 12.6 mistakes: 0.40 % and 99.60 %.

## In our project

Mistakes on the 3,115 rows for each of the ten seeds:

- **MLP:** between 14 and 25, average 20.5.
- **Boosting:** between 9 and 20, average 12.6.
- **Logistic regression:** always 256.

The ranges overlap. The best network beats the worst boosting model. A comparison with only one seed each could have gone either way. We do not choose models by accuracy but by [Log loss (binary cross-entropy)](37-log-loss.md).

## Common trap

Reporting accuracy without the share of the largest class, see [Baselines and the class share](40-baselines-and-class-share.md). In our data the lazy answer already gives 56 %.

## Check yourself

You improve from 98 % to 99 %. How many of the mistakes have you removed?
<details><summary>Answer</summary>

Half of them. The error falls from 2 % to 1 %.
</details>

---

← [Inductive bias](69-inductive-bias.md) · [All lessons](../README.md) · [Decision threshold and costs](71-decision-threshold.md) →
