# 4. Features, target and rows

> A table is all the machine sees of the world: one row per case, one column per clue.

**The story behind it:** [Eleven measurements to recognise a man](../history/04-features-and-target.md)  
**The maths behind it:** [Vectors, dot products and matrices](../../Math/lessons/19-vectors-and-matrices.md)

## Intuition

A detective gets a sheet for each case: height, shoe size, time of day. She never sees the scene itself. What is not on the sheet does not exist for her.

A model is in the same position. The columns are its **features**, the thing to predict is the **target**. A missing clue cannot be replaced by a cleverer model.

![Features, target and rows: Each row is a case and each column a clue. Taking away light hurts most, temperature hardly at all.](../images/04-features-and-target.png)

*What to see: Each row is a case and each column a clue. Taking away light hurts most, temperature hardly at all.*

## How it works

- **Row** (sample, observation): one case.
- **Feature** (input, variable): one clue. *Numeric* like temperature, or *categorical* like fruit.
- **Target** (label): the answer.

Data in such a table are called **tabular**. Pictures and text are different: a single pixel means nothing on its own, while a single column "CO₂" does.

## In our project

Five features and one target:

| Column | Type |
|---|---|
| `fruit` | categorical, 4 values |
| `temp_c`, `humidity_pct`, `co2_ppm` | whole numbers |
| `light_lux` | decimal number |
| `spoilage_risk` | target, 0 or 1 |

After encoding the fruit, each row has 8 numbers. **Missing clues** we would have liked: time, room, age of the fruit, ethylene.

*Extra experiment (not in the notebook):* we removed one feature at a time and trained boosting again. Without light the accuracy falls from 99.6 to 95.8 %. Without temperature it only falls to 99.5 %.

## Common trap

Adding an ID or a row number as a feature. The model finds accidental patterns in it that no new row will follow.

## Check yourself

Why is "removing a feature and retraining" not the same as "shuffling a feature"?
<details><summary>Answer</summary>

After retraining the model can use the other features as a replacement. After shuffling the finished model gets wrong values and cannot adapt. See [Explaining a model](46-explaining-models.md).
</details>

---

← [Classification](03-classification.md) · [All lessons](../README.md) · [Training and prediction](05-training-and-prediction.md) →
