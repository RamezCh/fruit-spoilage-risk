# 45. Speed and size

> Training happens rarely, predicting all the time. Count both, and ask whether it matters.

**The story behind it:** [Three minutes of talking a day](../history/45-speed-and-size.md)  
**The maths behind it:** [Computational cost and big O](../../Math/lessons/85-computational-cost.md)

## Intuition

A tailored suit takes weeks to make and seconds to put on. A toga is ready at once, but putting it on takes a quarter of an hour *every morning*. What is cheaper depends on how often you wear it.

![Speed and size: Boosting is quick to train and the network quick to predict. Logistic regression is quick at both.](../images/45-speed-and-size.png)

*What to see: Boosting is quick to train and the network quick to predict. Logistic regression is quick at both.*

## How it works

Ask four questions:
1. How long does one training take, and how long the whole **search**?
2. How long does one prediction take, alone and in a batch?
3. How large is the model? Does it fit on the device?
4. What does the application **need**?

Measure correctly: one warm-up call first, then many repetitions, same machine, same number of threads.

## In our project

| | Training | 3,115 rows | One row | Size |
|---|---|---|---|---|
| Logistic regression | 0.003 s | 0.10 ms | 0.06 ms | 9 numbers |
| MLP | 1.7 s | 0.45 ms | 0.04 ms | 4,801 numbers |
| Boosting | 0.04 s | 5.7 ms | 0.33 ms | 69 trees |

Boosting trains about 40 times faster, the network predicts about 13 times faster in a batch. **And it does not matter at all:** a sensor sends a value every few seconds or minutes, and all models answer in less than a thousandth of a second.

Computing time counted only during development: 179 s against 15 s for the search. That is the difference between "I'll try it quickly" and "I'll get a coffee".

## Common trap

Optimizing what is not a bottleneck. Reading the sensor over the radio takes far longer than any of these predictions.

## Check yourself

A model is to run on a watch with a small battery. What counts?
<details><summary>Answer</summary>

Size and energy per prediction. Training happens elsewhere.
</details>

---

← [Controlled experiments and ablations](44-controlled-experiments.md) · [All lessons](../README.md) · [Explaining a model](46-explaining-models.md) →
