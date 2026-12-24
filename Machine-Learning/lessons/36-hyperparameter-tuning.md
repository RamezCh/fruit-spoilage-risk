# 36. Hyperparameter tuning

> Try settings systematically, score them on validation data, and keep count.

**The story behind it:** [The settings of a world-class player](../history/36-hyperparameter-tuning.md)  
**The maths behind it:** [Random search](../../Math/lessons/68-random-search.md) · [Uniform and log-uniform distributions](../../Math/lessons/12-uniform-and-log-uniform.md)

## Intuition

Looking for the best radio station with six knobs. You cannot try everything. So you turn all of them at random, note the sound, and take the best one. That is **random search**, and it is better than its reputation.

![Hyperparameter tuning: Draw, train, score, choose. The bar below shows that the rows which stop the training are not the rows which give the score.](../images/36-hyperparameter-tuning.png)

*What to see: Draw, train, score, choose. The bar below shows that the rows which stop the training are not the rows which give the score.*

## How it works

1. Choose the knobs and sensible ranges. Rates on a log scale.
2. Draw settings at random.
3. Score each with the same folds and the same metric.
4. Take the best, or a simple one that is almost as good.

```python
space = [dict(lr=logu(1e-3, 3e-2), dropout=pick([0, .1, .2, .3]), ...) for _ in range(24)]
```

| Method | Good for |
|---|---|
| by hand | first impression |
| grid | one or two knobs |
| random | three or more knobs, simple and parallel |
| Bayesian | expensive trainings, learns from earlier trials |

## In our project

24 settings per method, 5 folds each: 120 trainings per method, 179 s for the network and 15 s for boosting.

One detail matters. Early stopping needs rows on which to stop. We took 15 % of the **training** part. If the validation fold had decided when to stop *and* given the score, the score would have been too good.

## How much does it bring?

Boosting: log loss from 0.025 to 0.017. Accuracy only from 99.3 to 99.5 %. Good features and clean data usually bring more.

## Common trap

Giving your favourite method more trials than its competitor. See [A fair comparison](43-fair-comparison.md).

## Check yourself

Why not simply take the training loss as the score?
<details><summary>Answer</summary>

It would always choose the largest model without brakes, because this fits the training data best.
</details>

---

← [A stress test with wrong labels](35-stress-test-with-noise.md) · [All lessons](../README.md) · [Model selection](37-model-selection.md) →
