# 78. Binomial distribution and add-one smoothing

> How many hits in n tries? And why "0 of 4" must not be read as "never".

**The story behind it:** [Will the sun rise tomorrow?](../history/78-binomial-and-smoothing.md)

## Intuition

A model makes a mistake on 0.5 % of all rows. How many mistakes will you see on 400 rows? On average 2. But it may well be 0 or 4. The **binomial distribution** gives the probability of every possible count.

Now the other way round. You tried four times and it never happened. Is it impossible? Surely not. A simple trick prevents such overconfident conclusions: pretend that you have seen **one success and one failure more**. The picture shows both ideas.

![Binomial distribution and add-one smoothing: A model that is not perfect gets a perfect score on 400 rows in 13 % of the cases. Smoothing gives "never happened" an honest error bar.](../images/78-binomial-and-smoothing.png)

*What to see: A model that is not perfect gets a perfect score on 400 rows in 13 % of the cases. Smoothing gives "never happened" an honest error bar.*

## The maths

$n$ independent tries with probability $p$:

$$P(X=k)=\binom nk p^k(1-p)^{n-k},\qquad E[X]=np,\qquad\mathrm{Var}(X)=np(1-p)$$

$\binom nk$ counts the orders in which $k$ hits can be spread over $n$ tries, see [Permutations and counting](25-permutations-and-counting.md). For rare events the result is close to the **Poisson distribution** with $\mu=np$: $P(X=k)\approx e^{-\mu}\mu^k/k!$.

Add-one smoothing estimates the share as

$$\tilde p=\frac{k+1}{n+2}$$

## Worked example

$n=400$, $p=0.005$: $P(0)=0.995^{400}=0.135$, $P(1)=0.271$, $P(2)=0.271$. So a perfect test score appears in 13 % of all cases, although the model is not perfect.

Smoothing for 0 of 4: $1/6=0.17$ instead of 0. For 0 of 400: $1/402=0.0025$. The more data, the less the trick matters.

## In our project

In the calibration plot some of the ten bins contain only a few rows. With the usual formula a bin with 0 of 4 would get an error bar of length **zero**, as if we were completely sure. We therefore calculate its error bars with $\tilde p$ and $n+2$.

## Common trap

The binomial distribution demands independent tries. Similar rows from one session come in clumps, and the true spread is larger, see [Dependent rows and effective sample size](83-dependent-rows.md).

## Check yourself

A drug was given to 10 patients and nobody had side effects. What is the smoothed estimate?
<details><summary>Answer</summary>

$1/12=8$ %. "None out of ten" says very little about rare side effects.
</details>

---

← [Temperature scaling](77-temperature-scaling.md) · [All lessons](../README.md) · [Standard error and the law of large numbers](79-standard-error.md) →
