# 13. Feature engineering

> Present the clues in a form that this model can use.

**The story behind it:** [From hand-made clues to learned ones](../history/13-feature-engineering.md)  
**The maths behind it:** [One-hot encoding](../../Math/lessons/26-one-hot-encoding.md) · [Standardization](../../Math/lessons/28-standardization.md) · [Skewness and the log transform](../../Math/lessons/27-skewness-and-log-transform.md) · [Interactions](../../Math/lessons/33-interactions.md)

## Intuition

The same information can be easy or hard to use. "Born on 24 December 1990" and "36 years old" say the same thing, but for a question about age the second form is ready to use.

Models have different talents. A tree does not mind odd scales. A network suffers from them. A linear model cannot combine two clues by itself: **you** have to do it.

![Feature engineering: With raw numbers the network fails, while boosting does not care. On the right the simple model catches up as soon as it gets the right columns.](../images/13-feature-engineering.png)

*What to see: With raw numbers the network fails, while boosting does not care. On the right the simple model catches up as soon as it gets the right columns.*

## How it works

- **Encode** categories as numbers without a false order.
- **Scale** columns to a common size.
- **Bend** long tails with a logarithm.
- **Combine** columns: ratios, differences, products.

## In our project

Fruit as four switches, light as $\log(1+x)$, everything numeric standardized.

*Extra experiment (not in the notebook):* accuracy in 5-fold cross-validation for three ways of presenting the same data.

| Inputs | Logistic regr. | MLP | Boosting |
|---|---|---|---|
| raw numbers, fruit as 0 to 3 | 91.7 % | **65.1 %** | 99.4 % |
| four switches, scaled | 90.8 % | 99.5 % | 99.3 % |
| plus log of light | 91.6 % | 99.6 % | 99.5 % |

For the network preparation is a question of life and death, for boosting it is irrelevant.

**The biggest surprise:** we gave logistic regression 16 extra columns, each sensor multiplied by each fruit switch. On the 3,115 test rows it rose from 91.8 to **99.0 %**. The "too simple" model had only been missing the right clues. This check is now part of the notebook (Sections 3.2 and 4.2).

## Common trap

Calculating a feature with the label or with future data. "Average risk of this room" is only allowed if the row itself and later rows are left out.

## Check yourself

Why does boosting not care about the logarithm?
<details><summary>Answer</summary>

A cut "light below 13" becomes "log light below 2.6". The same rows go left and right. Only the order counts.
</details>

---

← [Class balance](12-class-balance.md) · [All lessons](../README.md) · [Preprocessing pipelines](14-preprocessing-pipelines.md) →
