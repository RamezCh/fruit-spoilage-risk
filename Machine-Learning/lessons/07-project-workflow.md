# 7. The workflow of a project

> Question, data, split, baseline, model, tuning, one honest test. In this order.

**The story behind it:** [How a car maker, a computer company and an insurer agreed](../history/07-project-workflow.md)

## Intuition

A cook does not taste the soup only when the guests have finished. But he also does not let the guests taste twenty versions. There is an order: shop, prepare, cook, taste, season, **serve once**.

Most mistakes in machine learning are mistakes in the order. Looking at the test data too early cannot be undone.

![The workflow of a project: Exploring, baseline and tuning form a loop. The red door to the test data can be passed only once.](../images/07-project-workflow.png)

*What to see: Exploring, baseline and tuning form a loop. The red door to the test data can be passed only once.*

## How it works

1. **Question:** what is predicted, for whom, which mistake is worse?
2. **Data:** clean, remove copies.
3. **Split:** lock the test data away.
4. **Look:** explore only the development data.
5. **Baseline:** what does a simple answer achieve?
6. **Train and tune** with cross-validation.
7. **Test once.**
8. **Explain, doubt, report.**

Steps 4 to 6 form a loop. Between 6 and 7 there is a door that opens only once.

## In our project

The notebook follows exactly this order. Section 1.2 cleans, 1.3 splits, 1.4 explores the 1,600 development rows, 3.2 sets baselines, 3.4 searches, and only Section 4 opens the 400 and the 3,115 test rows.

## When to deviate

Exploration may send you back to cleaning. That is normal. What is not allowed is going back from step 7 to step 6 because the result was disappointing.

## Common trap

Starting with the model. The decisive finding of this project, that the labels follow sharp thresholds, came from step 4 with a tiny tree, not from the network.

## Check yourself

You find a cleaning mistake after opening the test set. What now?
<details><summary>Answer</summary>

Correct it, run everything again, and say so in the report. If the correction was made *because* of the test result, the test set has lost its innocence. New test data would be best.
</details>

---

← [Parameters and hyperparameters](06-parameters-and-hyperparameters.md) · [All lessons](../README.md) · [Labels and ground truth](08-ground-truth.md) →
