# 43. A fair comparison

> Same data, same effort, same rules. Otherwise you compare the effort and not the methods.

**The story behind it:** [Improvements that don't add up](../history/43-fair-comparison.md)  
**The maths behind it:** [Paired comparison](../../Math/lessons/82-paired-comparison.md) · [Confidence intervals](../../Math/lessons/80-confidence-intervals.md) · [Bootstrap and confidence intervals](../../Math/lessons/81-bootstrap.md)

## Intuition

Two cooks compete. One gets fresh vegetables and three hours, the other leftovers and ten minutes. The result says nothing about the cooks.

![A fair comparison: Six rules that were the same for both. With 400 rows the interval contains zero, with 3,115 rows it does not.](../images/43-fair-comparison.png)

*What to see: Six rules that were the same for both. With 400 rows the interval contains zero, with 3,115 rows it does not.*

## How it works

A checklist:
1. **Same rows** for training, validation and test.
2. **Same information** as input.
3. **Same number of trials** in tuning.
4. **Same rule** for choosing (one metric, fixed beforehand).
5. **Several seeds** for each.
6. **Paired** evaluation, row by row, with an interval for the *difference*.
7. Nothing is changed after opening the test set.

## In our project

| Rule | How we did it |
|---|---|
| Same folds | `folds` was created once and used everywhere |
| Same inputs | all models get the same 8 columns |
| Same effort | 24 random settings each |
| Same early stopping | 15 % of the training rows each |
| Same ending | 10 seeds, two locked test sets |

The result: a lead of boosting of 0.25 points in accuracy, 95 % interval 0.08 to 0.45. In log loss 0.006, interval −0.006 to 0.019, so not certain.

**What could still be unfair?** 24 trials cover five knobs better than six. The ranges were chosen by us. And the labels follow thresholds, which suits trees.

## Common trap

Comparing your own tuned model with somebody else's published number. Different split, different cleaning, different luck.

## Check yourself

Boosting gets 24 trials in 15 s, the network 24 trials in 179 s. Is "same number" fair, or should it be "same time"?
<details><summary>Answer</summary>

Both can be justified. Same number compares the methods, same time compares what you get for your money. Say which one you chose.
</details>

---

← [Repeated runs and seeds](42-repeated-runs.md) · [All lessons](../README.md) · [Controlled experiments and ablations](44-controlled-experiments.md) →
