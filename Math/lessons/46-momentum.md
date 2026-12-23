# 46. Momentum

> Do not start from zero at every step. Keep rolling.

**The story behind it:** [The heavy ball from Moscow](../history/46-momentum.md)

## Intuition

Replace the walker in the fog by a heavy ball. In a narrow canyon the walker zigzags between the walls, because the slope mostly points across. The ball remembers where it was going. The sideways pushes alternate and cancel, the small pushes along the canyon always agree and add up. The ball gains speed in the useful direction.

![Momentum: Without momentum the path shakes across the canyon. With momentum it gets to the other end faster, but overshoots. In our data the two settings behave the same, as the formula predicts.](../images/46-momentum.png)

*What to see: Without momentum the path shakes across the canyon. With momentum it gets to the other end faster, but overshoots. In our data the two settings behave the same, as the formula predicts.*

## The maths

$$\mathbf v_{t+1}=\mu \mathbf v_t+\mathbf g_t,\qquad\theta_{t+1}=\theta_t-\eta \mathbf v_{t+1}$$

$\mu$ is the share of the old speed that is kept, usually 0.9. Written out, the speed is a fading memory of all earlier slopes:

$$\mathbf v_{t+1}=\mathbf g_t+\mu\mathbf g_{t-1}+\mu^2\mathbf g_{t-2}+\dots$$

**Effective step size.** If the slope is always $\mathbf g$, the sum is $\mathbf g(1+\mu+\mu^2+\dots)=\mathbf g/(1-\mu)$. With $\mu=0.9$ the steps become **ten times** as large. If the slope alternates in sign, the sum tends to $\mathbf g/(1+\mu)$: about half.

## Worked example

Constant slope 1, $\mu=0.9$. Speeds: 1, then 1.9, then 2.71, then 3.44, and slowly towards 10.

## In our project

The formula predicts that SGD with rate 0.1 and momentum with rate 0.01 should behave alike. In our experiment their loss curves lie almost exactly on top of each other. It is a rare moment when a line of theory can be *seen* in a plot. Both ended at a validation loss of 0.022.

## Common trap

Switching on momentum without lowering the learning rate. You have just multiplied the step size by ten.

## Check yourself

What happens with $\mu=0$ and with $\mu=1$?
<details><summary>Answer</summary>

$\mu=0$ is plain gradient descent. $\mu=1$ has no friction: the ball never loses speed and swings around for ever.
</details>

---

← [Mini-batches and epochs](45-mini-batches.md) · [All lessons](../README.md) · [Exponential moving averages](47-moving-averages.md) →
