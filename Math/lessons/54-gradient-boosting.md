# 54. Gradient boosting

> Build a team in which each new member only repairs what the team still gets wrong.

**The story behind it:** [A bet about weak students](../history/54-gradient-boosting.md)

## Intuition

A golfer does not need a perfect first shot. She hits the ball roughly to the right place, looks at the remaining distance, and plays the next, smaller shot from there.

Boosting starts with one guess for everybody: the average. Then it looks at the errors and fits a small tree **to the errors**. It adds this tree to the team, looks at what is still wrong, and fits the next one. Each tree is weak. Together they are strong. The animation shows the sum getting closer to the target tree by tree.

![Gradient boosting: On the left the team's curve gets closer to the points. On the right you see what is still wrong, and the next small tree that repairs a part of it.](../images/54-gradient-boosting.gif)

*What to see: On the left the team's curve gets closer to the points. On the right you see what is still wrong, and the next small tree that repairs a part of it.*

## The maths

$$F_0=\log\frac{\bar y}{1-\bar y},\qquad F_m(\mathbf x)=F_{m-1}(\mathbf x)+\nu T_m(\mathbf x),\qquad p=\sigma(F)$$

What should the next tree learn? The direction in which the loss falls fastest:

$$r_i=-\frac{\partial\ell}{\partial F(\mathbf x_i)}=y_i-p_i$$

Truth minus prediction. So "fit the errors" is **gradient descent**, but the thing that moves is not a list of weights. It is the prediction for every row, a whole function. The value of each leaf comes from a Newton step, see [Taylor approximation and Newton's method](53-taylor-and-newton.md).

## Worked example

Squared error, target values 2, 4, 9, 11 at $x=1,2,3,4$. Start with the mean 6.5. Residuals: $-4.5,-2.5,2.5,4.5$. The best single cut is between 2 and 3, with means $-3.5$ and $3.5$. With $\nu=1$ the new predictions are 3, 3, 10, 10. The sum of squared errors falls from 53 to 4.

## In our project

Boosting is our best model: 99.6 % accuracy, 12.6 mistakes on 3,115 rows, trained in 0.04 seconds with a few dozen trees of at most 7 leaves.

## Common trap

Confusing it with a **random forest**. A forest grows deep trees independently and averages them, which mainly reduces variance. Boosting grows small trees one after another, which mainly reduces bias. So boosting *can* overfit with too many trees, see [Early stopping](65-early-stopping.md).

## Check yourself

What would boosting do if every tree had one leaf only?
<details><summary>Answer</summary>

Every tree would add the same number for all rows. The model could never learn more than the class share.
</details>

---

← [Taylor approximation and Newton's method](53-taylor-and-newton.md) · [All lessons](../README.md) · [Gradient descent in function space](55-functional-gradient-descent.md) →
