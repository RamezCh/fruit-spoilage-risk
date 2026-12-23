# 45. Mini-batches and epochs

> Ask 64 rows for the way instead of all 1,600. The answer is rough, but you can ask much more often.

**The story behind it:** [Learning from one example at a time](../history/45-mini-batches.md)

## Intuition

You want to know what a city thinks. You can ask everybody once a year or 64 people every day. The daily survey is noisy, but you can **react** to it 365 times.

Training works the same way. A **batch** is the small group asked for one step. When every row has been asked once, an **epoch** is over. Then the rows are shuffled and it starts again. The picture shows the paths: with all rows a calm line with few steps, with small batches a trembling line with many.

![Mini-batches and epochs: All rows give a calm path but few steps. Small batches tremble, get there with less work, and then keep dancing around the goal.](../images/45-mini-batches.png)

*What to see: All rows give a calm path but few steps. Small batches tremble, get there with less work, and then keep dancing around the goal.*

## The maths

The slope of a random batch $B$ is an unbiased estimate of the full slope:

$$E\left[\frac{1}{|B|}\sum_{i\in B}\nabla\ell_i\right]=\nabla L,\qquad\text{noise}\approx\frac{\sigma}{\sqrt{|B|}}$$

where $\sigma$ is the spread of the slopes of single rows. Four times as many rows halve the noise but cost four times the work. This is why small batches are efficient. The number of steps per epoch is $\lceil n/|B|\rceil$.

## Worked example

$n=1360$ training rows and $|B|=64$: $1360/64=21.25$, so 22 steps per epoch. The last batch has only 16 rows. Compared with $|B|=16$ the noise is half as large.

## In our project

The search tried 32, 64 and 128 rows, and 64 won. The final model trains on 1,360 rows, because 15 % of the 1,600 are held out for early stopping. The order of the rows is one of the reasons why ten seeds give ten different networks.

## Common trap

Forgetting to shuffle. If the file is sorted by fruit, the network sees only bananas for a while and forgets the oranges.

## Check yourself

You double the batch size. How many steps does an epoch have now, and how noisy are they?
<details><summary>Answer</summary>

Half as many, and the noise of each falls by the factor $\sqrt2$, to about 71 %.
</details>

---

← [Gradient descent, batches and the learning rate](44-gradient-descent.md) · [All lessons](../README.md) · [Momentum](46-momentum.md) →
