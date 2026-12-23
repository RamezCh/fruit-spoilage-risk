# 65. Early stopping

> Watch the mock exam while you study, and stop when it no longer improves.

**The story behind it:** [The laziest good idea in machine learning](../history/65-early-stopping.md)

## Intuition

Bread in the oven: too short and it is raw, too long and it is burnt. You do not set the time by theory. You look.

A model learns the big, simple patterns first, because they reduce the error most. The noise comes later. So there is a moment when it knows the pattern and has not yet learned the noise. We keep a few rows aside, check them after every epoch, and go back to the best moment. To avoid stopping because of one bad day we wait a while. That waiting time is the **patience**.

![Early stopping: The training loss keeps falling, but the validation loss turns. The dot marks the model we keep.](../images/65-early-stopping.png)

*What to see: The training loss keeps falling, but the validation loss turns. The dot marks the model we keep.*

## The maths

Keep the parameters with the smallest hold-out loss, and stop when there was no improvement for $P$ epochs:

$$t^{\ast}=\arg\min_t L_{\text{hold-out}}(\theta_t)$$

**Why it acts like a penalty.** On a bowl with curvature $\kappa$ gradient descent from zero reaches after $t$ steps the share $1-(1-\eta\kappa)^t$ of the way to the minimum. An L2 penalty stops at the share $\frac{\kappa}{\kappa+\lambda}$. For small values both agree if

$$\lambda\approx\frac{1}{\eta t}$$

**Few steps act like a strong penalty.** In both cases steep directions, which the data determine well, are learned, and flat ones, where noise rules, are held back.

## Worked example

$\eta=0.1$, $\kappa=0.5$, $t=10$: share $1-0.95^{10}=0.40$. With $\lambda=1/(0.1\cdot10)=1$ the penalty gives $0.5/1.5=0.33$. Not equal, but alike.

## In our project

It is the most useful regularizer for both methods. In the stress test it gave the lowest log loss of all (0.119). For boosting the number of trees plays the role of epochs: with wrong labels 45 trees gave 0.12 and 400 trees 0.33. We take the hold-out rows from the training part, 15 % of it, so the validation fold stays honest.

## Common trap

Stopping by looking at the test data. The test then helped to build the model and is no longer a test.

## Check yourself

Why go *back* to the best epoch, and not simply keep the last one?
<details><summary>Answer</summary>

Because of the patience. The last epoch is already $P$ epochs past the best one.
</details>

---

← [Dropout](64-dropout.md) · [All lessons](../README.md) · [Label noise](66-label-noise.md) →
