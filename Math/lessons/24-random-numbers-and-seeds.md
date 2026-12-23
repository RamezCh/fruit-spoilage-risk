# 24. Random numbers and seeds

> A computer cannot roll dice. It calculates numbers that look random, always the same ones from the same start.

**The story behind it:** [A roulette wheel in Santa Monica](../history/24-random-numbers-and-seeds.md)

## Intuition

Take a very well shuffled book of random digits. The **seed** says on which page to open it. Same page, same digits. Another page, other digits that look just as random. The computer does not store the book. It calculates the next digit from the current one with a fixed recipe.

This is a feature. Our work can be random (so it is fair) *and* repeatable (so others can check it). The picture shows a good generator next to a bad one: plot pairs of successive numbers and the bad recipe reveals itself as stripes.

![Random numbers and seeds: Pairs of successive numbers fill the square without a pattern, or fall on stripes if the recipe is bad. The same seed gives the same row of numbers.](../images/24-random-numbers-and-seeds.png)

*What to see: Pairs of successive numbers fill the square without a pattern, or fall on stripes if the recipe is bad. The same seed gives the same row of numbers.*

## The maths

A simple recipe is the linear congruential generator

$$x_{k+1}=(a x_k+c)\bmod m,\qquad u_k=x_k/m\in[0,1)$$

The numbers repeat after at most $m$ steps. Good modern generators have astronomically long periods and pass many statistical tests.

A uniform number $u$ can be turned into any distribution. For example, "Bad" with probability $p$ is simply $u\lt p$.

## Worked example

$a=5,\ c=3,\ m=16$, seed 7: next is $(35+3)\bmod16=6$, then $33\bmod16=1$, then $8$. Start again at 7 and you get the same sequence.

## In our project

Seed 42 fixes the sample and the splits. The final models were trained with **ten seeds**. For the MLP a seed changes the starting weights, the order of rows, dropout and the early-stopping split. For boosting it changes the split and the features tried. The spread of the ten results tells us how much is luck.

## Common trap

Trying many seeds and reporting the best one. That is choosing a lucky dice roll. Report the mean and the spread.

## Check yourself

Two people use seed 42 but get different results. How?
<details><summary>Answer</summary>

Another library version, another order of random calls, or parallel computing. The seed fixes the sequence, not the way it is used.
</details>

---

← [Floating-point numbers](23-floating-point-numbers.md) · [All lessons](../README.md) · [Permutations and counting](25-permutations-and-counting.md) →
