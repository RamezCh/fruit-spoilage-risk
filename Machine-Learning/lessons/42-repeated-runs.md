# 42. Repeated runs and seeds

> One training run is an anecdote. Ten runs are a result.

**The story behind it:** [Is seed 3407 all you need?](../history/42-repeated-runs.md)  
**The maths behind it:** [Random numbers and seeds](../../Math/lessons/24-random-numbers-and-seeds.md) · [Mean, variance and standard deviation](../../Math/lessons/03-mean-and-variance.md)

## Intuition

You throw one dart and hit the bullseye. Are you good? Throw ten. The average shows the skill, the scatter shows how much luck was involved.

![Repeated runs and seeds: The dots of one method lie far apart although only the seed changes. The averages are what counts.](../images/42-repeated-runs.png)

*What to see: The dots of one method lie far apart although only the seed changes. The averages are what counts.*

## How it works

Chance enters at many points: starting weights, order of the rows, dropout, feature subsets, the split for early stopping. The **seed** fixes them all, but only for one particular course.

- **Fixed seed:** the run can be repeated exactly.
- **Several seeds:** you see how much the result depends on chance.

You need both. Report mean and spread, and say *what* the spread refers to: seeds, folds or test rows.

## In our project

Every final model was trained with ten seeds. Mistakes on the 3,115 rows:

- **MLP:** 14 to 25
- **Boosting:** 9 to 20
- **Logistic regression:** always 256, since nothing about it is random

The ranges overlap: the best network (14) beats the worst boosting model (20). If each side had been run only once, boosting would have looked better in 91 % of all pairings and the network in 8 %. And a single run would never have told us how large the lead really is.

A second hint came earlier. In the search the network got 0.021, later with the same settings and folds but another order of rows 0.046. The same model, twice the loss.

## Common trap

Trying 50 seeds and reporting the best. That is tuning on luck.

A second trap: spread over seeds does not include the luck of the *test rows*. For this there is the bootstrap.

## Check yourself

Is seed 42 better than others?
<details><summary>Answer</summary>

No. It is a joke from *The Hitchhiker's Guide to the Galaxy*. Any fixed number does the job.
</details>

---

← [Using probabilities in practice](41-probabilities-in-practice.md) · [All lessons](../README.md) · [A fair comparison](43-fair-comparison.md) →
