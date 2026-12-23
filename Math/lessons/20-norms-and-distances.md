# 20. Norms and distances

> One number for the length of an arrow, and with it a measure of how far apart two things are.

**The story behind it:** [Taxi drivers in geometry](../history/20-norms-and-distances.md)

## Intuition

How long is an arrow that goes 3 to the right and 4 up? As the crow flies it is 5. A taxi that has to follow the streets drives 7. Both are fair answers. Each way of measuring a length is called a **norm**.

The set of all points at distance 1 shows the character of a norm. For the crow it is a circle, for the taxi a square standing on its corner. The picture shows both.

![Norms and distances: The crow flies 5 and the taxi drives 7. Without scaling, CO₂ decides nearly the whole distance and temperature hardly counts.](../images/20-norms-and-distances.png)

*What to see: The crow flies 5 and the taxi drives 7. Without scaling, CO₂ decides nearly the whole distance and temperature hardly counts.*

## The maths

$$\lVert\mathbf x\rVert_2=\sqrt{\sum_i x_i^2},\qquad\lVert\mathbf x\rVert_1=\sum_i|x_i|$$

A norm must be positive except for the zero vector, must scale with the arrow, and must obey the triangle inequality $\lVert\mathbf a+\mathbf b\rVert\le\lVert\mathbf a\rVert+\lVert\mathbf b\rVert$: a detour is never shorter. The distance between two points is the length of their difference, $\lVert\mathbf a-\mathbf b\rVert$.

## Worked example

Banana $(1,0,0,0)$ and orange $(0,1,0,0)$ differ by $(1,-1,0,0)$: distance $\sqrt2=1.41$. The same holds for every other pair of fruits.

## In our project

- **Weight decay** punishes $\lVert\boldsymbol\theta\rVert_2^2$, the squared length of all weights together, see [Weight decay and the L2 penalty](63-weight-decay.md).
- **One-hot encoding** puts all fruits at the same distance, see [One-hot encoding](26-one-hot-encoding.md).
- **Standardizing** matters because a distance adds the squares of all columns. Without it CO₂ with its hundreds would drown the temperature.

## Common trap

Adding squared differences of columns with different units. 1 degree and 1 ppm are not comparable until you scale them.

## Check yourself

What are both norms of $(-3,4)$?
<details><summary>Answer</summary>

Crow: $\sqrt{9+16}=5$. Taxi: $3+4=7$.
</details>

---

← [Vectors, dot products and matrices](19-vectors-and-matrices.md) · [All lessons](../README.md) · [Transpose, outer product and elementwise product](21-outer-and-elementwise-products.md) →
