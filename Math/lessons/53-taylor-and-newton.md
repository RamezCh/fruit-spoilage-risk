# 53. Taylor approximation and Newton's method

> Replace a difficult curve by a simple parabola, and jump straight to its lowest point.

**The story behind it:** [A method Newton would hardly recognise](../history/53-taylor-and-newton.md)

## Intuition

You know the height of a road where you stand. That is a guess for the height ahead: flat. Add the slope: a better guess, a straight line. Add how the slope changes: a parabola that hugs the road for quite a while. This is **Taylor's** idea: near a point, every smooth function looks like a simple one.

**Newton** uses the parabola to find a valley. Gradient descent only knows the slope and must guess the step length. Newton also knows the curvature. In a narrow bend he takes a short step, on a wide plain a long one. In the picture he reaches the minimum in a few jumps.

![Taylor approximation and Newton's method: Each extra term fits the curve better around the dot. Newton jumps from 0.5 to 0.75 to 0.9375, and the goal is 1.](../images/53-taylor-and-newton.png)

*What to see: Each extra term fits the curve better around the dot. Newton jumps from 0.5 to 0.75 to 0.9375, and the goal is 1.*

## The maths

$$f(x+d)\approx f(x)+f'(x) d+\tfrac12f''(x) d^2$$

The right side is a parabola in $d$. Set its derivative to zero:

$$f'(x)+f''(x) d=0\quad\Rightarrow\quad d=-\frac{f'(x)}{f''(x)}$$

**Slope divided by curvature.** Near a minimum the number of correct digits roughly doubles with every step.

## Worked example

$f(x)=x-\log x$ has its minimum at 1. $f'=1-\frac1x$, $f''=\frac1{x^2}$. Start at 0.5: $f'=-1$, $f''=4$, step $+0.25$, new $x=0.75$. Next: 0.9375, then 0.9961.

## In our project

Boosting uses exactly this in every leaf. For the rows in leaf $j$ the slopes are $g_i=p_i-y_i$ and the curvatures $h_i=p_i(1-p_i)$. The best leaf value is one Newton step:

$$w_j=-\frac{\sum g_i}{\sum h_i+\lambda}=\frac{\sum(y_i-p_i)}{\sum p_i(1-p_i)+\lambda}$$

The penalty $\lambda$ makes the denominator larger and the step more careful. For our network Newton would need a $4801\times4801$ table of curvatures, which is why networks use [Adam and AdamW](48-adam-and-adamw.md).

## Common trap

Far from the minimum the parabola can be a poor picture, and Newton can jump away. If the curvature is negative, he even runs uphill.

## Check yourself

A leaf holds 4 rows with $y=1$, all currently predicted $p=0.5$. What is the Newton value with $\lambda=0$?
<details><summary>Answer</summary>

$\frac{4\cdot0.5}{4\cdot0.25}=2$. The score rises by 2 and the prediction to $\sigma(2)=0.88$.
</details>

---

← [Gini impurity](52-gini-impurity.md) · [All lessons](../README.md) · [Gradient boosting](54-gradient-boosting.md) →
