# 50. Learning-rate schedules and the cosine

> Take big steps while you are far away and small ones when you are close.

**The story behind it:** [Cooling metal, falling stairs and warm restarts](../history/50-cosine-schedule.md)

## Intuition

Parking a car: drive fast on the road, slow down in the car park, creep into the space. With one constant speed you are either late or you hit the wall.

In training the noise of the batches keeps shaking the weights. With large steps they dance around the minimum and never settle. A **schedule** lowers the learning rate over time so that the dance calms down. The cosine curve does it smoothly: slow at first, quicker in the middle, slow again at the end.

![Learning-rate schedules and the cosine: The rate falls gently instead of in stairs. With a constant rate the end of training is a dance around the goal, with the cosine it settles.](../images/50-cosine-schedule.png)

*What to see: The rate falls gently instead of in stairs. With a constant rate the end of training is a dance around the goal, with the cosine it settles.*

## The maths

$$\eta_t=\frac{\eta_0}{2}\left(1+\cos\frac{\pi t}{T}\right)$$

At $t=0$ the cosine is 1 and $\eta=\eta_0$. At $t=T/2$ it is 0 and $\eta=\eta_0/2$. At $t=T$ it is $-1$ and $\eta=0$.

**Why any decay helps.** For a noisy slope on a simple bowl the weights end up in a cloud around the minimum whose variance is roughly proportional to $\eta$. Halve the rate and the cloud shrinks.

## Worked example

$\eta_0=0.003$, $T=300$. Epoch 0: 0.003. Epoch 75: $0.0015 (1+0.707)=0.00256$. Epoch 150: 0.0015. Epoch 225: 0.00044. Epoch 300: 0.

## In our project

The search chose the cosine schedule for the final MLP. In the stress test with wrong labels the schedule **alone** helped only a little: 98.2 % against 97.6 % without anything, while dropout, early stopping or weight decay reached 99.2 %. It calms the end of training but does not forbid memorizing.

With early stopping training often ends long before epoch 300. Then only the first part of the cosine is used.

## Common trap

Choosing $T$ much too large. The rate never becomes small, and the schedule has no effect.

## Check yourself

What is the learning rate after one third of the training?
<details><summary>Answer</summary>

$\frac{\eta_0}{2}(1+\cos60°)=0.75 \eta_0$.
</details>

---

← [Weight initialization](49-weight-initialization.md) · [All lessons](../README.md) · [Decision trees](51-decision-trees.md) →
