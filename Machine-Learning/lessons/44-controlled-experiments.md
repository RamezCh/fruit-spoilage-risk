# 44. Controlled experiments and ablations

> Change one thing at a time. Otherwise you do not know what helped.

**The story behind it:** [Twelve sailors with scurvy](../history/44-controlled-experiments.md)  
**The maths behind it:** [Mean, variance and standard deviation](../../Math/lessons/03-mean-and-variance.md)

## Intuition

You have a headache. You drink water, take a tablet, open the window and lie down. An hour later you feel better. Why? You will never know.

![Controlled experiments and ablations: One dot per row means one change at a time. The last row shows that brakes together can do harm that none of them does alone.](../images/44-controlled-experiments.png)

*What to see: One dot per row means one change at a time. The last row shows that brakes together can do harm that none of them does alone.*

## How it works

- **One change:** everything else stays fixed, including the folds and seeds.
- **A control:** always include the version without a change.
- **Ablation:** take a finished model and remove one component after the other. What hurts was important.
- **Interactions:** some things only help together. Therefore also test "everything on".

## In our project

Section 3.5 is built like this: the same large network and exactly one brake each, plus *none* and *all four*. The whole thing twice, with clean and with damaged labels: 2 × 6 × 5 = 60 trainings.

"All four" was worth it. With wrong labels it gave the best accuracy but the **worst** log loss (0.148 compared with 0.119 for early stopping alone). Nobody could have predicted that from the single results.

The optimizer comparison shows when "one change" is *not* enough. Changing only the optimizer at a fixed learning rate would have been controlled and wrong at the same time, since each needs its own rate. So we varied the rate as well.

## Common trap

Changing two things, being pleased, and naming the more interesting one in the report.

## Check yourself

You want to know whether the logarithm of light helps. What does the experiment look like?
<details><summary>Answer</summary>

The same model, folds and seeds, once with and once without the logarithm. Compare per fold. In our extra experiment it made no clear difference.
</details>

---

← [A fair comparison](43-fair-comparison.md) · [All lessons](../README.md) · [Speed and size](45-speed-and-size.md) →
