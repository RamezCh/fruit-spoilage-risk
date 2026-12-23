# 84. Permutation importance

> Shuffle one input and see how much the model suffers.

**The story behind it:** [Shuffling, from a cup of tea to black boxes](../history/84-permutation-importance.md)

## Intuition

Which musician matters most to the orchestra? Let one of them play random notes and listen to how much worse it sounds. If nobody notices, he was not important for *this* orchestra.

We take the finished model and the test rows and shuffle a single column, for example light. Every row now has the light value of another row. The column still looks the same as a whole, but its connection to the label is cut. The additional mistakes are the importance of light.

![Permutation importance: Shuffling one column breaks its connection to the label. Light matters most for both models.](../images/84-permutation-importance.png)

*What to see: Shuffling one column breaks its connection to the label. Light matters most for both models.*

## The maths

$$I_j=\text{error}\left(\text{column }j\text{ shuffled}\right)-\text{error}\left(\text{original}\right)$$

Repeat with several shuffles and average.

**What it measures:** how much this model relies on this column. **What it does not measure:** whether the column *causes* anything.

**Related inputs** cause trouble in two ways. The model may use either of two similar columns, so shuffling one does little harm and both look unimportant. And shuffling creates impossible rows, for example a fur coat at 35 °C, on which the model has never been tested.

## Worked example

Error before: 0.4 %. After shuffling light: 23.2 %. Importance: 22.8 percentage points.

## In our project

Light is the most important input for both models, with about 20 to 23 points. That is odd for spoilage, but it agrees with our clue that the labels follow a rule about light. The models differ in the rest: the MLP relies strongly on fruit and temperature (17 and 19 points), boosting much less (6 and 9). Two models with almost the same accuracy use different reasons.

## Common trap

Calculating it on the training data. An overfitted model looks as if it needs even the noise columns.

## Check yourself

A column has importance 0. May you delete it?
<details><summary>Answer</summary>

From this model's point of view, probably. But a similar column may be standing in for it. Delete it, train again and compare.
</details>

---

← [Dependent rows and effective sample size](83-dependent-rows.md) · [All lessons](../README.md) · [Computational cost and big O](85-computational-cost.md) →
