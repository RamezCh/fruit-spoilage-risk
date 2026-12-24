# 40. Error analysis

> Do not only count the mistakes. Look at them.

**The story behind it:** [A white mask](../history/40-error-analysis.md)  
**The maths behind it:** [Confusion matrix, precision, recall and F1](../../Math/lessons/72-confusion-matrix-and-f1.md)

## Intuition

A football coach does not only read the score. He watches the goals conceded. All three came from the left side? Then he knows what to train on Monday.

![Error analysis: An average of 8 % hides a fruit with 32 %. On the right only the first bars are real problems, most of the others are bad luck of a single model.](../images/40-error-analysis.png)

*What to see: An average of 8 % hides a fruit with 32 %. On the right only the first bars are real problems, most of the others are bad luck of a single model.*

## How it works

1. Split the mistakes by **type**: missed or false alarm.
2. Split by **group**: fruit, season, sensor.
3. Look at individual rows, best at the ones where the model was *surely* wrong.
4. Ask: is information missing, is the label wrong, or is the model to blame?

```python
wrong = big_test[(p > .5) != y]
wrong.groupby("fruit").size() / big_test.groupby("fruit").size()
```

## In our project

Error rates on 3,115 rows by fruit:

| Fruit | Logistic regr. | MLP | Boosting |
|---|---|---|---|
| Banana | **32.5 %** | 1.4 % | 1.0 % |
| Pineapple | 11.1 % | 0.2 % | 0.2 % |
| Tomato | 1.9 % | 1.0 % | 0.5 % |
| Orange | 0.8 % | 0.2 % | 0.2 % |

An average of 8 % hides that one fruit is almost unusable. The cause was quickly found: for bananas the rule runs *against* the common trend.

Bananas are also hardest for the strong models. They have the fewest rows and the most complicated rule.

*Extra look (not in the notebook):* the ten boosting models made a mistake on 41 different rows altogether, but only on 5 of them **all ten** were wrong. Most of the mistakes are bad luck of a single model.

## Common trap

Small groups. "50 % errors for mango" with two rows says nothing. Always state the number.

## Check yourself

A model has 95 % accuracy, in one group of customers 70 %. May it be used?
<details><summary>Answer</summary>

Not without a decision about this group. The average must not hide that some people are served much worse.
</details>

---

← [Choosing a metric](39-choosing-metrics.md) · [All lessons](../README.md) · [Using probabilities in practice](41-probabilities-in-practice.md) →
