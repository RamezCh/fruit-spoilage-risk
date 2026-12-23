# 1. Sums, products and argmin

> Three short signs that replace long sentences: add everything, multiply everything, find the best input.

**The story behind it:** [Euler picks a Greek letter](../history/01-sums-products-and-argmin.md)

## Intuition

A shopping bill adds many prices. Instead of writing "price 1 plus price 2 plus ..." we write one sign, **Σ**, and say where to start and stop. **Π** does the same for multiplying. In the picture the sign is a machine: rows go in one by one and a single number comes out.

**min** and **argmin** are easy to confuse. Ask for the lowest point of a valley. *How low is it?* is the **min**. *Where is it?* is the **argmin**. Training a model is always the second question: we want the weights, not only the loss.

![Sums, products and argmin: Many numbers go in and one comes out. In the valley the min is the height of the lowest point and the argmin is its place.](../images/01-sums-products-and-argmin.png)

*What to see: Many numbers go in and one comes out. In the valley the min is the height of the lowest point and the argmin is its place.*

## The maths

$$\sum_{i=1}^n x_i=x_1+x_2+\dots+x_n,\qquad \prod_{i=1}^n x_i=x_1\cdot x_2\cdots x_n$$

Constants may be pulled out of a sum, and sums can be split:

$$\sum_i(a x_i+b y_i)=a\sum_i x_i+b\sum_i y_i$$

The best input is written

$$\hat\theta=\arg\min_\theta L(\theta)\quad\text{which means}\quad L(\hat\theta)=\min_\theta L(\theta)$$

## Worked example

For $x=(2,3,4)$ the sum is 9 and the product is 24. For $f(t)=(t-3)^2+5$ the minimum is 5 and the argmin is 3.

## In our project

The log loss is a sum over rows divided by $n$. The likelihood is a product over rows. Boosting sums the slopes of all rows in a leaf. The hyperparameter search is an argmin over 24 configurations.

## Common trap

$\sum x_i^2$ is not $(\sum x_i)^2$. For $x=(2,3)$ the first is 13, the second 25.

## Check yourself

What is $\sum_{i=1}^{4} 5$?
<details><summary>Answer</summary>

20. There is no $i$ inside, so the constant 5 is simply added four times.
</details>

---

[All lessons](../README.md) · [Percentages, percentage points and ratios](02-percentages-and-ratios.md) →
