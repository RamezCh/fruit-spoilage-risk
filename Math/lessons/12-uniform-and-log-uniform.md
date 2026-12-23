# 12. Uniform and log-uniform distributions

> Every value equally likely, or every order of magnitude equally likely.

**The story behind it:** [The dirty first pages](../history/12-uniform-and-log-uniform.md)

## Intuition

Throw a dart blindly at a ruler from 0.001 to 1. Nine out of ten darts land above 0.1. If you are looking for a good learning rate, that is a waste: the small values are hardly ever tried.

Now use a ruler on which 0.001, 0.01, 0.1 and 1 have equal distances. The same blind darts now give every **order of magnitude** the same chance. This is the log-uniform distribution. The picture shows both.

![Uniform and log-uniform distributions: Count the darts in each decade. Uniform darts hardly ever hit small values, log-uniform darts give every decade its share.](../images/12-uniform-and-log-uniform.png)

*What to see: Count the darts in each decade. Uniform darts hardly ever hit small values, log-uniform darts give every decade its share.*

## The maths

Uniform between $a$ and $b$:

$$f(x)=\frac{1}{b-a},\qquad E[X]=\frac{a+b}{2},\qquad\mathrm{Var}(X)=\frac{(b-a)^2}{12}$$

Log-uniform: draw $U$ uniformly between $\log a$ and $\log b$ and take $X=e^U$. Then

$$f(x)=\frac{1}{x\log(b/a)},\qquad P(c\le X\le d)=\frac{\log(d/c)}{\log(b/a)}$$

Only the **ratio** $d/c$ counts.

## Worked example

Learning rates from 0.001 to 0.03, log-uniform. The chance of a value below 0.01 is $\log10/\log30=0.68$. With a uniform draw it would be $0.009/0.029=0.31$.

## In our project

- The search draws learning rates, weight decay, shrinkage and the leaf penalty log-uniformly, and layers or leaves from lists.
- **Starting weights** are uniform. He's rule wants variance $2/n_{\text{in}}$. A uniform draw from $-c$ to $c$ has variance $c^2/3$, so $c=\sqrt{6/n_{\text{in}}}$.

## Common trap

Log-uniform needs a lower limit above 0. To allow "no weight decay at all" you have to add it as a separate choice.

## Check yourself

What is the variance of a uniform draw between $-1$ and $1$?
<details><summary>Answer</summary>

$2^2/12=1/3$.
</details>

---

← [The law of large numbers](11-law-of-large-numbers.md) · [All lessons](../README.md) · [Exponential function and logarithm](13-exponential-and-logarithm.md) →
