# 13. Exponential function and logarithm

> The exponential turns adding into multiplying. The logarithm turns it back.

**The story behind it:** [Twenty years of calculating to save others the work](../history/13-exponential-and-logarithm.md)

## Intuition

Fold a sheet of paper: every fold *doubles* the thickness. Growth that multiplies at every step is **exponential**. The **logarithm** asks the opposite question: how many steps did it take?

On a normal axis equal distances mean equal *differences*. On a logarithmic axis equal distances mean equal *factors*: from 1 to 10 is as far as from 10 to 100. The picture shows our loss curves both ways. On the normal axis the training curve soon looks like zero. On the log axis we can see that it keeps falling, until it is thousands of times lower than the validation curve.

![Exponential function and logarithm: The two functions mirror each other. The same two loss curves look very different on a normal and on a logarithmic axis.](../images/13-exponential-and-logarithm.png)

*What to see: The two functions mirror each other. The same two loss curves look very different on a normal and on a logarithmic axis.*

## The maths

$$e=\lim_{n\to\infty}\left(1+\frac1n\right)^n\approx2.71828,\qquad \log(e^x)=x$$

Three rules do most of the work:

$$\log(ab)=\log a+\log b,\qquad \log\frac ab=\log a-\log b,\qquad \log a^k=k\log a$$

What makes $e$ special is that $e^x$ is its own derivative: the growth rate equals the current size. The slope of $\log x$ is $1/x$. In machine learning $\log$ nearly always means the natural logarithm.

## Worked example

The likelihood of 1,000 independent rows, each with probability 0.9, is $0.9^{1000}\approx1.7\cdot10^{-46}$. Such numbers soon become too small for a computer. The logarithm is harmless: $1000\cdot\log0.9\approx-105.4$.

## In our project

- **Log loss** uses it to turn a product of probabilities into a sum, see [Log loss (binary cross-entropy)](37-log-loss.md).
- **Light** gets $\log(1+x)$, because a few readings above 90 lux would otherwise squeeze all others together. The $1+$ keeps zero allowed.
- **Learning rates** are searched on a log scale, because the step from 0.001 to 0.01 matters as much as the step from 0.01 to 0.1.

## Common trap

A straight line on a log axis is exponential change, not linear change. Always read the axis first.

## Check yourself

What is $\log 1$, and what does it say about the loss of a perfect prediction?
<details><summary>Answer</summary>

It is 0. A prediction of probability 1 for what really happens costs nothing.
</details>

---

← [Uniform and log-uniform distributions](12-uniform-and-log-uniform.md) · [All lessons](../README.md) · [Continuous, smooth and piecewise functions](14-continuity-and-piecewise-functions.md) →
