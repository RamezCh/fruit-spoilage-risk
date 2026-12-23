# 61. Overfitting, bias and variance

> Too simple misses the pattern. Too flexible learns the noise.

**The story behind it:** [From Occam's razor to the double descent](../history/61-bias-and-variance.md)

## Intuition

Three tailors make a suit. The first sells one size for everybody: it fits nobody well (**underfitting**). The second takes your measure sensibly. The third copies every wrinkle of the shirt you wore that day. It fits perfectly, until you change your shirt (**overfitting**).

Look at the same thing with many samples. The simple model gives nearly the same answer each time, but always the same wrong one: high **bias**. The flexible model is right on average, but each time different: high **variance**. We want a small sum of both.

![Overfitting, bias and variance: Thin lines are fits to 25 different samples. Too simple means all wrong in the same way, too flexible means each wrong in its own way.](../images/61-bias-and-variance.png)

*What to see: Thin lines are fits to 25 different samples. Too simple means all wrong in the same way, too flexible means each wrong in its own way.*

## The maths

For squared error with $y=f(x)+\varepsilon$ and noise variance $\sigma^2$:

$$E\left[(y-\hat f(x))^2\right]=\underbrace{\left(f(x)-E[\hat f(x)]\right)^2} _ {\text{bias}^2}+\underbrace{\mathrm{Var}\left(\hat f(x)\right)} _ {\text{variance}}+\underbrace{\sigma^2} _ {\text{noise}}$$

The average runs over all training sets we might have received. The noise is the floor that no model can break.

In practice we cannot see bias and variance directly. We look at the **gap**: training loss low and validation loss high means overfitting. Both high means underfitting.

## Worked example

A model misses the truth by 0.3 on average and scatters around its own mean with a standard deviation of 0.4; the noise variance is 0.05. Expected squared error: $0.09+0.16+0.05=0.30$.

## In our project

**Underfitting:** logistic regression has training and validation loss near 0.27. **Overfitting:** without regularization the training loss of a large network falls to 0.00001 while its validation loss rises again after 10 to 15 epochs. Its accuracy stays at 99.4 %. It does not make more mistakes, it becomes too *sure* of them.

## Common trap

Looking at accuracy only. Our network overfits clearly in its probabilities, and accuracy does not show it.

## Check yourself

You get ten times more data. Which part shrinks, bias or variance?
<details><summary>Answer</summary>

Variance. The bias of a method that is too simple stays, see [Learning curves](67-learning-curves.md).
</details>

---

← [Risk and generalization](60-risk-and-generalization.md) · [All lessons](../README.md) · [Bayes' rule and priors](62-bayes-rule-and-priors.md) →
