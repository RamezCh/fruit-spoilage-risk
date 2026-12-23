# 11. The law of large numbers

> Averages of many independent values settle down at the expected value.

**The story behind it:** [Twenty years for one theorem](../history/11-law-of-large-numbers.md)

## Intuition

Toss a coin ten times and seven heads are no surprise. Toss it ten thousand times and 70 % heads would be a sensation. Chance does not disappear, but it is **diluted**.

The coin never "repairs" an unlucky start. The early surplus stays, it just becomes tiny compared with the growing number of tosses. The picture shows both at once: the share of heads calms down while the *difference* between heads and tails keeps wandering.

![The law of large numbers: The same five experiments twice. The share of heads settles at one half, while the surplus of heads or tails keeps wandering.](../images/11-law-of-large-numbers.png)

*What to see: The same five experiments twice. The share of heads settles at one half, while the surplus of heads or tails keeps wandering.*

## The maths

For independent $X_i$ with the same expected value $\mu$:

$$\bar X_n=\frac1n\sum_{i=1}^n X_i\to\mu\qquad\text{as }n\to\infty$$

Why? The variance of the average is $\sigma^2/n$. Chebyshev's inequality turns that into a guarantee:

$$P(|\bar X_n-\mu|\ge\varepsilon)\le\frac{\sigma^2}{n\varepsilon^2}$$

The right side goes to 0 for every $\varepsilon\gt0$.

## Worked example

Fair coin, $\sigma^2=0.25$, $\varepsilon=0.05$. With 1,000 tosses: at most $0.25/(1000\cdot0.0025)=0.1$. The true probability is only about 0.002. Chebyshev is safe but very cautious.

## In our project

- The average loss on a test set is close to the true loss only because of this law.
- It also says what it needs: **independent** rows from the **same** source. A test from another storage room is a different source.
- We average over 10 seeds, so that luck in training is diluted.

## Common trap

Believing in a law of *small* numbers. In 10 or 20 cases almost any share can appear by chance.

## Check yourself

After 100 tosses you have 60 heads. What share do you expect after another 900 tosses?
<details><summary>Answer</summary>

$(60+450)/1000=51$ %. The next tosses are expected to be half and half. Nothing is made up for.
</details>

---

← [Expected value and the rules of variance](10-expected-value.md) · [All lessons](../README.md) · [Uniform and log-uniform distributions](12-uniform-and-log-uniform.md) →
