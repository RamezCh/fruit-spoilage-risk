# 16. Derivative and chain rule

> The derivative is the slope at one point. The chain rule multiplies slopes along a chain.

**The story behind it:** [The bitterest quarrel in mathematics](../history/16-derivative-and-chain-rule.md)

## Intuition

Zoom in on a smooth curve. The closer you look, the straighter it gets. The slope of that straight piece is the **derivative**. It answers: if I nudge the input a tiny bit, how much does the output move?

Now connect machines in a row. The first doubles every nudge, the second triples it. Together a nudge becomes six times as large. That is the **chain rule**: sensitivities along a chain multiply. The animation shows how a line through two points turns into the tangent as the points move together.

![Derivative and chain rule: The second point slides towards the first, and the line through both turns into the tangent. The slope settles at 1.](../images/16-derivative-and-chain-rule.gif)

*What to see: The second point slides towards the first, and the line through both turns into the tangent. The slope settles at 1.*

## The maths

$$f'(x)=\lim_{h\to0}\frac{f(x+h)-f(x)}{h},\qquad \frac{d}{dx}f(g(x))=f'(g(x))\cdot g'(x)$$

Useful ones: $(x^2)'=2x$, $(e^x)'=e^x$, $(\log x)'=1/x$.

At a minimum of a smooth function the slope is zero. That is why setting the derivative to zero finds candidates for the best value.

## Worked example

How does the loss react to the score $z$ when the truth is Bad ($y=1$)? The chain is $z\to p=\sigma(z)\to\ell=-\log p$.

$$\frac{d\ell}{dz}=\frac{d\ell}{dp}\cdot\frac{dp}{dz}=-\frac1p\cdot p(1-p)=p-1$$

The complicated parts cancel. What remains is *prediction minus truth*.

## In our project

This one line drives both methods. The network sends $p-y$ backwards through its layers ([Backpropagation](43-backpropagation.md)), and boosting fits its next tree to $y-p$ ([Gradient boosting](54-gradient-boosting.md)).

## Common trap

A slope of zero does not have to be a minimum. It can be a maximum, or a flat place on the way down.

## Check yourself

What is the derivative of $(3x+1)^2$ at $x=1$?
<details><summary>Answer</summary>

$2(3x+1)\cdot3=6\cdot4=24$. Outer slope times inner slope.
</details>

---

← [The cosine](15-cosine.md) · [All lessons](../README.md) · [Second derivative, curvature and convexity](17-second-derivative-and-convexity.md) →
