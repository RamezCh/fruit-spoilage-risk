# 15. The cosine

> The horizontal position on a turning wheel. It measures agreement between directions and gives a gentle S-shaped descent.

**The story behind it:** [From the stars to the wheel](../history/15-cosine.md)

## Intuition

Sit on a big wheel of radius 1. Your horizontal distance from the axis is the **cosine** of the angle: 1 at the start on the right, 0 at the top, −1 on the left. In time this gives a wave.

Two properties make it useful. It starts and ends **gently**, because near the turning points your horizontal position hardly changes. And it compares **directions**: 1 for the same direction, 0 for a right angle, −1 for opposite.

![The cosine: The indigo bar on the wheel is the cosine. Unrolled over time it becomes a wave. For two arrows it measures how much they agree.](../images/15-cosine.gif)

*What to see: The indigo bar on the wheel is the cosine. Unrolled over time it becomes a wave. For two arrows it measures how much they agree.*

## The maths

On the unit circle the point at angle $\varphi$ is $(\cos\varphi,\sin\varphi)$. Angles are measured in radians: half a turn is $\pi\approx3.14$. Useful values:

$$\cos0=1,\quad\cos\frac\pi3=\frac12,\quad\cos\frac\pi2=0,\quad\cos\pi=-1$$

The derivative of $\cos\varphi$ is $-\sin\varphi$, which is 0 at the start and at half a turn.

To turn the swing from 1 to −1 into a descent from 1 to 0, shift and halve it: $\frac12(1+\cos\varphi)$. For two arrows:

$$\cos\theta=\frac{\mathbf a\cdot\mathbf b}{\lVert\mathbf a\rVert\lVert\mathbf b\rVert}$$

## Worked example

$\mathbf a=(1,0)$ and $\mathbf b=(1,1)$: $\cos\theta=1/\sqrt2=0.707$, an angle of 45 degrees.

## In our project

- The learning rate of the final network follows half a cosine wave, see [Learning-rate schedules and the cosine](50-cosine-schedule.md).
- The slope is steepest along the gradient because $\cos0=1$ is the largest value, see [Partial derivatives and the gradient](18-gradient.md).

## Common trap

Degrees and radians. In nearly every programming language `cos(180)` is not −1, because it expects radians.

## Check yourself

What is $\frac12(1+\cos\varphi)$ at $\varphi=\frac\pi2$?
<details><summary>Answer</summary>

One half. A quarter turn is the middle of the descent.
</details>

---

← [Continuous, smooth and piecewise functions](14-continuity-and-piecewise-functions.md) · [All lessons](../README.md) · [Derivative and chain rule](16-derivative-and-chain-rule.md) →
