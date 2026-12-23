# 17. Second derivative, curvature and convexity

> The second derivative says how the slope changes. If it is never negative, the function is a bowl with one bottom.

**The story behind it:** [The engineer who found an inequality](../history/17-second-derivative-and-convexity.md)

## Intuition

Driving a car: the position changes with **speed**, the speed changes with **acceleration**. The second derivative is the acceleration of a function. Positive means the curve bends upwards like a bowl, negative means it bends downwards like a hill.

A function that bends upwards everywhere is **convex**. Its great gift: there is no false valley. Whoever walks downhill in small steps ends at the bottom. The picture sends marbles down a bowl and down a bumpy landscape: in the bowl all of them meet, in the other one the start decides.

![Second derivative, curvature and convexity: Four marbles start in the same places. In the bowl they all meet. On the bumpy ground two of them get stuck in the higher valley.](../images/17-second-derivative-and-convexity.gif)

*What to see: Four marbles start in the same places. In the bowl they all meet. On the bumpy ground two of them get stuck in the higher valley.*

## The maths

$f''(x)$ is the derivative of $f'(x)$. A function is convex if every chord lies above the curve:

$$f(ta+(1-t)b)\le tf(a)+(1-t)f(b)\qquad\text{for }0\le t\le1$$

If $f''$ exists, this is the same as $f''(x)\ge0$ everywhere. For chance quantities it gives **Jensen's inequality**: $f(E[X])\le E[f(X)]$.

With many inputs the second derivatives form a table, the **Hessian**.

## Worked example

Loss for a Bad row as a function of the score: $\ell(z)=\log(1+e^{-z})$. First derivative $p-1$, second derivative $p(1-p)$. This is always positive, so the loss is convex in $z$.

## In our project

- **Logistic regression** is convex in its weights. Every start gives the same result, so it has no error bar over seeds.
- **The network** is not convex. Ten seeds end in ten different places, with 14 to 25 mistakes on the large test.
- **Boosting** uses $p(1-p)$ as the curvature of every row, see [Leaf values and split gain](56-leaf-values-and-split-gain.md).

## Common trap

Not convex does not mean hopeless. Large networks have very many good valleys, and the ones we find are usually good enough.

## Check yourself

Is $-\log p$ convex for $p\gt0$?
<details><summary>Answer</summary>

Yes. The first derivative is $-1/p$, the second $1/p^2\gt0$.
</details>

---

← [Derivative and chain rule](16-derivative-and-chain-rule.md) · [All lessons](../README.md) · [Partial derivatives and the gradient](18-gradient.md) →
