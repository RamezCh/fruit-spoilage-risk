# 19. Vectors, dot products and matrices

> A vector is a list of numbers with a direction. A matrix is a machine that turns one vector into another.

**The story behind it:** [From counting rods to a bridge in Dublin](../history/19-vectors-and-matrices.md)

## Intuition

One reading from our storage room is a list of 8 numbers. Think of it as a point, or as an arrow from the origin to that point. That is a **vector**.

The **dot product** multiplies two lists entry by entry and adds up. It measures agreement: large when the arrows point the same way, zero at a right angle, negative when they oppose. A neuron does precisely this. Its weights describe a pattern, and the dot product says how well the input matches it.

A **matrix** is a stack of such patterns, one per row. Multiplying by it asks all questions at once. Geometrically it stretches, turns or shears space, but straight lines stay straight, as the picture shows.

![Vectors, dot products and matrices: The dot product is the shadow of x on w times the length of w. The matrix bends the grid, but every line stays straight.](../images/19-vectors-and-matrices.png)

*What to see: The dot product is the shadow of x on w times the length of w. The matrix bends the grid, but every line stays straight.*

## The maths

$$\mathbf w\cdot\mathbf x=\sum_i w_ix_i=\lVert\mathbf w\rVert\lVert\mathbf x\rVert\cos\theta,\qquad (W\mathbf x) _ i=\sum_j W_{ij}x_j$$

An $m\times n$ matrix takes $n$ numbers and returns $m$. The **transpose** $W^\top$ swaps rows and columns: it carries information back in the other direction. The **Hadamard product** $\mathbf a\odot\mathbf b$ simply multiplies matching entries.

## Worked example

$\mathbf w=(2,-1)$ and $\mathbf x=(3,4)$: $\mathbf w\cdot\mathbf x=6-4=2$. With the second row $(0,1)$ added, the matrix maps $(3,4)$ to $(2,4)$.

## In our project

The first layer of our network is a $64\times8$ matrix: 64 neurons, 8 inputs. Forward we use $W$, backwards the error travels through $W^\top$, and $\odot$ switches off the neurons that were silent. All three appear in one formula in [Backpropagation](43-backpropagation.md).

## Common trap

$AB$ is usually not $BA$. First putting on socks and then shoes is not the same as the reverse.

## Check yourself

What is the dot product of $(1,2)$ and $(-2,1)$, and what does it mean?
<details><summary>Answer</summary>

$-2+2=0$. The arrows are at a right angle: no agreement and no disagreement.
</details>

---

← [Partial derivatives and the gradient](18-gradient.md) · [All lessons](../README.md) · [Norms and distances](20-norms-and-distances.md) →
