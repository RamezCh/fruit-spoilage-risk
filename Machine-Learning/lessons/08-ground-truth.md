# 8. Labels and ground truth

> The model learns what the labels say, not what is true. Always ask who wrote the labels, and how.

**The story behind it:** [Fifty thousand strangers and three million pictures](../history/08-ground-truth.md)  
**The maths behind it:** [Label noise](../../Math/lessons/66-label-noise.md)

## Intuition

A student learns from a teacher who confuses crows with ravens. The student becomes excellent at making the same mistake, and gets full marks in the teacher's exam.

A model does the same. Its test score measures agreement with the **label maker**. Whether the label maker is right is a question no score can answer.

![Labels and ground truth: The score compares the model with the label. Nobody has compared either of them with the real fruit.](../images/08-ground-truth.png)

*What to see: The score compares the model with the label. Nobody has compared either of them with the real fruit.*

## How it works

Labels come from different sources, with different weaknesses:

- **Observation:** somebody checked the fruit. Expensive, close to the truth.
- **Experts:** judgement, sometimes contradictory.
- **A rule or threshold:** cheap, consistent, and only as good as the rule.
- **A proxy:** something easy to measure stands for the real thing. "Doctor ordered antibiotics" for "patient is infected".

## In our project

The data description does not say how `Good` and `Bad` were assigned. Three clues point to a rule or to the recording session, not to observed spoilage:
1. Among 8,115 rows there is **not one contradiction**: equal inputs always have the same label. Real fruit is not that orderly.
2. One light threshold labels all 457 oranges correctly.
3. Bananas are often `Bad` at 24 °C and always `Good` at 26 °C.

So 99.6 % means: *the rule was recovered*. It does not mean: *spoilage can be predicted*.

## What you can do

Ask the people who made the data. Look for contradictions. Fit a tiny tree and check whether its rules make sense to an expert.

## Common trap

A score near 100 % is a reason for suspicion first, and for joy second.

## Check yourself

Two experts agree on 90 % of the cases. Your model reaches 97 % agreement with expert A. Is it better than expert B?
<details><summary>Answer</summary>

You cannot say so. It imitates A better than B does. Whether A is right is another question.
</details>

---

← [The workflow of a project](07-project-workflow.md) · [All lessons](../README.md) · [Exploratory data analysis](09-exploratory-data-analysis.md) →
