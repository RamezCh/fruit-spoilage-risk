# 63. Weight decay and the L2 penalty

> Every weight pays rent for being large, so only useful ones stay large.

**The story behind it:** [Three inventions of the same rubber band](../history/63-weight-decay.md)

## Intuition

Tie every weight to zero with a rubber band. The data can pull it away, but only if it is worth the effort. Weights that merely chase noise snap back.

Why are small weights good? A large weight means that a tiny change of the input changes the output strongly: a nervous, jagged function. Small weights give calm, smooth ones. The picture shows the same flexible curve with a weak, a sensible and a too strong rubber band.

![Weight decay and the L2 penalty: The same curve with a weak, a sensible and a too strong rubber band. Compare the size of the weights below each one.](../images/63-weight-decay.png)

*What to see: The same curve with a weak, a sensible and a too strong rubber band. Compare the size of the weights below each one.*

## The maths

$$\tilde L(\theta)=L(\theta)+\frac\lambda2\lVert\theta\rVert^2$$

The slope of the penalty is $\lambda\theta$, so gradient descent becomes

$$\theta_{t+1}=(1-\eta\lambda) \theta_t-\eta\nabla L(\theta_t)$$

Before every step each weight shrinks by a small factor. Hence *decay*.

**A second reading.** Suppose we believe before seeing any data that weights are probably small, like a bell curve around zero. The most probable weights after seeing the data are then exactly those of the penalized problem. The penalty is a **prior opinion**.

For the simplest case, one weight with loss $\frac12(\theta-\hat\theta)^2$, the solution is $\theta=\hat\theta/(1+\lambda)$.

## Worked example

$\eta=0.01$, $\lambda=0.1$: every step multiplies the weight by 0.999. Without any pull from the data, half of it is gone after about 693 steps.

## In our project

We use AdamW, where the decay stays outside the adaptive scaling, see [Adam and AdamW](48-adam-and-adamw.md). In the stress test with wrong labels weight decay alone raised accuracy from 97.6 % to 99.2 %. The search for the final MLP preferred almost none, because dropout, early stopping and the schedule already did the job.

Boosting has the same idea: $\lambda$ in the leaf formula pulls leaf values towards zero.

## Common trap

Forgetting to scale the inputs. The rubber band is equally strong for all weights. An input in tiny units needs a large weight and is punished unfairly, see [Standardization](28-standardization.md).

## Check yourself

What happens to the model when $\lambda$ becomes huge?
<details><summary>Answer</summary>

All weights go to zero. The model ignores its inputs: maximal underfitting.
</details>

---

← [Bayes' rule and priors](62-bayes-rule-and-priors.md) · [All lessons](../README.md) · [Dropout](64-dropout.md) →
