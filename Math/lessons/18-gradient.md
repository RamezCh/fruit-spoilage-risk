# 18. Partial derivatives and the gradient

> With many inputs, the gradient is the arrow that points straight uphill.

**The story behind it:** [A harp, a triangle and flowing heat](../history/18-gradient.md)

## Intuition

You stand on a hillside. Facing east, the ground rises gently. Facing north, it rises steeply. These two slopes are the **partial derivatives**. Put them together as an arrow and you get the **gradient**: the direction in which the ground rises fastest. Its length says how steep it is there.

On a map with contour lines the gradient always crosses the lines at a right angle. Walking *along* a contour line does not change your height, so the steepest way must be perpendicular to it. To get down, turn around and walk against the arrow.

![Partial derivatives and the gradient: The black arrows point straight uphill and cross the contour lines at right angles. The indigo arrows are the way down.](../images/18-gradient.png)

*What to see: The black arrows point straight uphill and cross the contour lines at right angles. The indigo arrows are the way down.*

## The maths

$$\nabla f=\left(\frac{\partial f}{\partial x_1},\dots,\frac{\partial f}{\partial x_n}\right)$$

A partial derivative treats all other variables as constants. For a small step $\mathbf d$:

$$f(\mathbf x+\mathbf d)\approx f(\mathbf x)+\nabla f\cdot\mathbf d$$

The dot product equals $\lVert\nabla f\rVert \lVert\mathbf d\rVert\cos\theta$. It is largest when $\mathbf d$ points along the gradient and most negative when it points the opposite way. This is the reason why $-\nabla f$ is the direction of steepest descent.

## Worked example

$f(x,y)=x^2+3y^2$. Then $\nabla f=(2x,6y)$. At $(2,1)$ the gradient is $(4,6)$. A small step downhill goes in direction $(-4,-6)$, not straight towards the minimum at $(0,0)$.

## In our project

Our network has 4,801 weights, so its gradient is an arrow with 4,801 components. Each says whether one weight should go up or down, and how urgently. Training follows it in small steps, see [Gradient descent, batches and the learning rate](44-gradient-descent.md).

## Common trap

The gradient is only a **local** compass. It knows the slope under your feet, not where the valley is.

## Check yourself

The gradient is the zero vector. What does the ground look like there?
<details><summary>Answer</summary>

It is flat in every direction: a minimum, a maximum or a saddle.
</details>

---

← [Second derivative, curvature and convexity](17-second-derivative-and-convexity.md) · [All lessons](../README.md) · [Vectors, dot products and matrices](19-vectors-and-matrices.md) →
