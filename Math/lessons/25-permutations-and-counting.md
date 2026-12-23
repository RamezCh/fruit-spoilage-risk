# 25. Permutations and counting

> How many orders, how many combinations? The numbers explode much faster than we feel.

**The story behind it:** [Bells, poems and playing cards](../history/25-permutations-and-counting.md)

## Intuition

Three books can stand on a shelf in 6 orders. Ten books in more than three million. Every new book can go into every gap of every earlier order, so the numbers **multiply**.

A **permutation** is one such order. Shuffling means drawing one of them, each with the same chance. The picture shows how a fair shuffle works: pick one of the remaining cards again and again.

![Permutations and counting: The shuffle fixes one place after another, drawing from the cards that are left. The number of orders grows by a larger factor with every book.](../images/25-permutations-and-counting.png)

*What to see: The shuffle fixes one place after another, drawing from the cards that are left. The number of orders grows by a larger factor with every book.*

## The maths

If you make one choice after another, multiply the numbers of options. This gives

$$n!=n(n-1)\cdots2\cdot1,\qquad\binom nk=\frac{n!}{k!(n-k)!}$$

The first counts all orders of $n$ things, the second the ways to choose $k$ of them if the order does not matter.

The **Fisher–Yates shuffle** walks through the list from the end and swaps each place with a random one that is not yet fixed. All $n!$ orders are then equally likely.

## Worked example

Choosing 2 of 4 fruits: $\binom42=6$ pairs. Two hidden layers with 3 widths, 4 dropout rates, 3 batch sizes and 2 schedules: $3\cdot3\cdot4\cdot3\cdot2=216$ combinations, before even one learning rate is chosen.

## In our project

- The optimizer comparison needs $4\cdot6\cdot5=120$ trainings: optimizers, rates, folds.
- A full grid would be hopeless, so we draw 24 configurations at random, see [Random search](68-random-search.md).
- Every epoch permutes the rows, so that the batches differ. The folds are drawn after a shuffle.
- [Permutation importance](84-permutation-importance.md) permutes one column.

## Common trap

Sorting by "random" rules or swapping each place with *any* place looks fair but is not. Use the library function.

## Check yourself

Five folds in a random order: how many orders are there?
<details><summary>Answer</summary>

$5!=120$.
</details>

---

← [Random numbers and seeds](24-random-numbers-and-seeds.md) · [All lessons](../README.md) · [One-hot encoding](26-one-hot-encoding.md) →
