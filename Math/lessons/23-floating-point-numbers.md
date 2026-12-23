# 23. Floating-point numbers

> A computer has a fixed number of digits. Most of the time you do not notice, and sometimes it breaks everything.

**The story behind it:** [A third of a second](../history/23-floating-point-numbers.md)

## Intuition

Imagine a calculator that keeps only three digits but may move the decimal point: 1.23, 0.00123 and 123,000 are all possible. 1.234 is not. That is a **floating-point number**: a few digits and an exponent.

So the numbers a computer knows are not spread evenly. Near zero they are close together, far away there are large gaps. The picture shows this ruler. If you add something tiny to something large, the tiny part can fall into a gap and vanish.

![Floating-point numbers: The representable numbers get sparser as they grow. A long product falls to zero, the sum of logs does not. The naive loss breaks where the safe one goes on.](../images/23-floating-point-numbers.png)

*What to see: The representable numbers get sparser as they grow. A long product falls to zero, the sum of logs does not. The naive loss breaks where the safe one goes on.*

## The maths

$$x=\pm m\cdot2^e$$

with a fixed number of binary digits for $m$. The relative rounding error is at most about $6\cdot10^{-8}$ for `float32` and $10^{-16}$ for `float64`.

Three tricks used in this project:

- **Logs instead of products:** $\sum\log p_i$ instead of $\prod p_i$.
- **Loss from the score:** instead of $-\log\sigma(z)$ calculate $\max(0,-z)+\log(1+e^{-|z|})$. It never takes the logarithm of 0.
- **Clipping:** replace $p$ by at least $10^{-15}$ before taking the logarithm.

## Worked example

Score $z=-800$, truth Bad. $e^{800}$ is too large for `float64`, so $p$ becomes 0 and $-\log0$ infinite. The safe formula gives $800+\log(1+e^{-800})=800$. Correct.

## In our project

The network gives out a score, and `BCEWithLogitsLoss` applies the safe formula. For the metrics we convert to `float64` before the sigmoid. In the bootstrap we clip at $10^{-15}$. And `log1p` calculates $\log(1+x)$ exactly even for tiny $x$.

## Common trap

Testing decimals with `==`. In nearly every language `0.1 + 0.2 == 0.3` is false, because 0.1 has no finite binary form.

## Check yourself

Why does $(10^{20}+1)-10^{20}$ give 0 on a computer?
<details><summary>Answer</summary>

`float64` keeps about 16 digits. The 1 is the 21st digit and gets lost in the first step.
</details>

---

← [Eigenvalues and conditioning](22-eigenvalues-and-conditioning.md) · [All lessons](../README.md) · [Random numbers and seeds](24-random-numbers-and-seeds.md) →
