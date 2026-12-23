# 22. Eigenvalues and conditioning

> Every valley has main axes. If one is far steeper than the other, walking down becomes hard.

**The story behind it:** [Turing measures annoyance](../history/22-eigenvalues-and-conditioning.md)

## Intuition

Pull on a rubber sheet. Most arrows drawn on it change their direction. A few special ones only become longer or shorter. They are the **eigenvectors**, and the stretching factor is the **eigenvalue**.

In a valley these special directions are the axes of the ellipses on the map, and the eigenvalues say how steep each axis is. If both are similar, the valley is a round bowl. If one is a thousand times larger, it is a canyon. The ratio is called the **condition number**. It tells you how annoying the walk will be.

![Eigenvalues and conditioning: Most arrows turn, two directions only stretch. Standardizing brings the condition number of our sensors from 2,740 down to 3.3.](../images/22-eigenvalues-and-conditioning.png)

*What to see: Most arrows turn, two directions only stretch. Standardizing brings the condition number of our sensors from 2,740 down to 3.3.*

## The maths

$$A\mathbf v=\lambda\mathbf v,\qquad\kappa=\frac{\lambda_{\max}}{\lambda_{\min}}$$

On the valley $f=\frac12\mathbf x^\top A\mathbf x$ gradient descent shrinks each axis by its own factor $1-\eta\lambda$ per step. The steepest axis limits the step: $\eta\lt2/\lambda_{\max}$. The flattest axis then moves slowly. With the best fixed step the error shrinks per step by

$$\frac{\kappa-1}{\kappa+1}$$

## Worked example

$\kappa=3$: factor 0.5, so 10 steps reduce the error a thousandfold. $\kappa=2740$: factor 0.99927, and the same result takes about 9,500 steps.

## In our project

We calculated $\kappa$ for the four sensor columns of our development data (mean removed). Raw units: about **2,740**. With log light and standardized: about **3.3**. This is the reason behind [Standardization](28-standardization.md) in one number. Momentum and Adam are other answers to the same problem, see [Momentum](46-momentum.md).

The eigenvalues also explain [Early stopping](65-early-stopping.md): steep axes are learned first, flat ones late. Stopping early leaves the flat ones out.

## Common trap

Standardizing makes the columns equally wide but does not remove correlation between them. So $\kappa$ becomes small, but not 1.

## Check yourself

What are the eigenvalues of a matrix with 2 and 5 on the diagonal and zeros elsewhere?
<details><summary>Answer</summary>

2 and 5. The axes themselves are the eigenvectors. $\kappa=2.5$.
</details>

---

← [Transpose, outer product and elementwise product](21-outer-and-elementwise-products.md) · [All lessons](../README.md) · [Floating-point numbers](23-floating-point-numbers.md) →
