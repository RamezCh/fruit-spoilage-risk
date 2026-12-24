# 38. How much data is enough?

> Train on growing portions and watch the curve. It tells you whether collecting more is worthwhile.

**The story behind it:** [A billion words and an unreasonable effect](../history/38-how-much-data.md)  
**The maths behind it:** [Learning curves](../../Math/lessons/67-learning-curves.md)

## Intuition

Learning a language: the first 1,000 words change everything, the next 1,000 help, words 20,001 to 21,000 are hardly noticed. At some point another hour of vocabulary brings less than an hour of conversation.

![How much data is enough?: The straight model is flat from early on. The two others make their last large step before 800 rows.](../images/38-how-much-data.png)

*What to see: The straight model is flat from early on. The two others make their last large step before 800 rows.*

## How it works

Train the same model on 100, 200, 400 ... rows and always validate on the same rows.

| Curve | Meaning | What to do |
|---|---|---|
| still falls at the end | data are missing | collect more |
| flat, large gap | overfitting | brakes or more data |
| flat, no gap, bad | model too simple | better model or features |
| flat, no gap, good | done | stop |

## In our project

Validation log loss:

| Rows | Logistic regr. | MLP | Boosting |
|---|---|---|---|
| 100 | 0.337 | 0.217 | 0.196 |
| 400 | 0.277 | 0.045 | 0.055 |
| 1,280 | 0.269 | 0.046 | 0.020 |
| 4,280 | 0.262 | 0.023 | 0.017 |

Between 400 and 800 rows the two strong methods made their last large step. More than three times as much data than we had improved them only by less than the spread of the folds. So the recommended 2,000 rows were enough.

**But:** more rows *of the same kind*. New rooms, new seasons and new fruits would be worth far more than another 10,000 rows from the same sessions.

## Common trap

Reading the curve point by point. The network is *worse* with 1,280 rows than with 800. That is chance, not a law.

## Check yourself

Your curve is flat at 80 % and training accuracy is also 80 %. The boss offers a million more rows. Do you accept?
<details><summary>Answer</summary>

Thank him and ask for better features instead. The model is too simple for the task or information is missing.
</details>

---

← [Model selection](37-model-selection.md) · [All lessons](../README.md) · [Choosing a metric](39-choosing-metrics.md) →
