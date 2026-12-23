# 68. Random search

> If you do not know which knob matters, turn all of them at random.

**The story behind it:** [Why throwing darts beats a tidy grid](../history/68-random-search.md)

## Intuition

You search for the best sound on a mixing desk with two knobs. A **grid** tries 3 positions of each: 9 trials. But suppose only one knob matters. Then the grid has tested only **3 different** settings of it, each three times.

Choose 9 random points instead. Every point has its own value of the important knob: **9 different** settings for the same price. You do not have to know in advance which knob is the important one. The picture shows this directly in the shadows on the axes.

![Random search: Look at the dots on the curve above. Nine grid points test only three values of the important knob, nine random points test nine.](../images/68-random-search.png)

*What to see: Look at the dots on the curve above. Nine grid points test only three values of the important knob, nine random points test nine.*

## The maths

Call the best 5 % of all configurations "good". One random trial misses them with probability 0.95. After $n$ trials

$$P(\text{at least one good})=1-0.95^n$$

This does not depend on the number of knobs.

For quantities such as the learning rate we draw on a **log scale**: $\eta=10^u$ with $u$ uniform. Otherwise, between 0.001 and 0.1, about 90 % of the trials would land above 0.01.

## Worked example

$n=24$: $1-0.95^{24}\approx0.71$. $n=59$: $0.95$. With 60 random trials you hit the best 5 % with about 95 % certainty.

## In our project

24 random configurations for each method, all scored on the same five folds by log loss. The equal budget keeps the race fair. The winners: MLP 0.021 ± 0.009, boosting 0.017 ± 0.002 (standard errors). The runners-up were within one or two standard errors, so the exact winning values are partly luck.

## Common trap

Reporting the best validation score as the performance of the model. It is the winner of 24 noisy scores and therefore too good, see [Training, validation and test data](30-train-validation-test.md).

## Check yourself

The best learning rate lies at the edge of your range. What now?
<details><summary>Answer</summary>

Extend the range in that direction and search again. The real optimum may be outside.
</details>

---

← [Learning curves](67-learning-curves.md) · [All lessons](../README.md) · [Inductive bias](69-inductive-bias.md) →
