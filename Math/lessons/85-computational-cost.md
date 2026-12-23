# 85. Computational cost and big O

> Not how long it takes, but how the time grows.

**The story behind it:** [From a Persian name to a million-dollar question](../history/85-computational-cost.md)

## Intuition

You look for a name in a telephone book. Page by page, a book twice as thick takes twice as long. If you open it in the middle and throw away one half each time, a book twice as thick costs just **one** more step.

Seconds depend on your computer. *How the time grows* does not. **Big O** describes this growth and ignores everything that does not matter for large problems.

![Computational cost and big O: The network calculates more per row but takes less time, because many multiplications run at once. Counting steps is not the same as using a stopwatch.](../images/85-computational-cost.png)

*What to see: The network calculates more per row but takes less time, because many multiplications run at once. Counting steps is not the same as using a stopwatch.*

## The maths

$f(n)=O(g(n))$ means that from some size on $f(n)\le C\cdot g(n)$ for a constant $C$.

| Growth | n = 1,000 | n = 1,000,000 | Example |
|---|---|---|---|
| log n | 10 | 20 | halving |
| n | 1,000 | 1,000,000 | reading once |
| n log n | 10,000 | 20,000,000 | sorting |
| n² | 1,000,000 | 10¹² | all pairs |

**Matrix times vector:** $m\cdot n$ multiplications for an $m\times n$ matrix.

**Our MLP per row:** $8\cdot64+64\cdot64+64=4672$ multiplications. **Boosting per row:** number of trees times depth, so with 69 trees and depth about 4 fewer than 300 comparisons.

## Worked example

Boosting needs far fewer steps per row, and yet it is *slower* in our measurement. Why? Matrix products run in parallel on the processor, many numbers per tick. A tree must wait for each answer before it knows the next question. In addition there is a fixed cost for every call. Big O hides such constants.

## In our project

Training: boosting 0.04 s, MLP 1.7 s. Prediction for 3,115 rows: MLP 0.5 ms, boosting 5.7 ms. The search with 24 configurations and 5 folds took 15 s and 179 s.

## Common trap

Believing big O for small problems. For $n=8$ a "slow" method with little overhead often wins. Measure.

## Check yourself

You double the training rows and the number of epochs. How does the training time of the MLP change?
<details><summary>Answer</summary>

It quadruples: twice as many steps per epoch, and twice as many epochs.
</details>

---

← [Permutation importance](84-permutation-importance.md) · [All lessons](../README.md)
