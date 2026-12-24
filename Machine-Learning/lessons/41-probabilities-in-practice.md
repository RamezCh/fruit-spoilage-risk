# 41. Using probabilities in practice

> A percentage is only useful if it means what it says, and if somebody acts on it.

**The story behind it:** [What do you mean by "serious possibility"?](../history/41-probabilities-in-practice.md)  
**The maths behind it:** [Calibration and ECE](../../Math/lessons/76-calibration.md) · [Decision threshold and costs](../../Math/lessons/71-decision-threshold.md) · [Proper scoring rules](../../Math/lessons/38-proper-scoring-rules.md)

## Intuition

"Probably" can mean 55 % or 95 %. If two people understand it differently, the warning is worthless. A number helps, but only if it is **honest**: of all days with "30 % rain" it should rain on about 30 %.

![Using probabilities in practice: Colours stand for an example of three actions. Our two strong models hardly ever use the middle.](../images/41-probabilities-in-practice.png)

*What to see: Colours stand for an example of three actions. Our two strong models hardly ever use the middle.*

## How it works

Three steps from the model to the action:
1. **Check** whether the probabilities are calibrated (reliability diagram).
2. **Repair** if necessary, with validation data.
3. **Choose thresholds** by cost, often more than one:

| P(Bad) | Action |
|---|---|
| below 5 % | do nothing |
| 5 to 50 % | have a look today |
| above 50 % | correct the room at once |

(The limits are an example. They must come from the operator.)

## In our project

| | ECE | Predictions between 0.1 and 0.9 |
|---|---|---|
| Logistic regression | 0.066 | 41.9 % |
| MLP | 0.0046 | 1.2 % |
| Boosting | 0.0035 | 0.6 % |

The two strong models are well calibrated, but they almost never say anything in between. So we cannot judge whether their "40 %" would be honest. There are only a handful of such rows.

## Common trap

Reading a sorting score as a probability. Not every model gives genuine percentages. Check before you put a "%" behind the number.

## Check yourself

A model always says 44 %, exactly the share of `Bad`. Is it calibrated? Is it useful?
<details><summary>Answer</summary>

Perfectly calibrated and useless. Calibration alone is not enough, the model must also separate the cases.
</details>

---

← [Error analysis](40-error-analysis.md) · [All lessons](../README.md) · [Repeated runs and seeds](42-repeated-runs.md) →
