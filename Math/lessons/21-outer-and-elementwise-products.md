# 21. Transpose, outer product and elementwise product

> Three small operations that turn backpropagation into one line.

**The story behind it:** [The schoolteacher ahead of his time](../history/21-outer-and-elementwise-products.md)

## Intuition

**Transpose:** tip a table over its diagonal, so that rows become columns.

**Elementwise product:** two lists of the same length, multiplied place by place. If one of them contains only ones and zeros, it works like a stencil: some values pass, the others are wiped out.

**Outer product:** a multiplication table. Every entry of one list meets every entry of the other. Two short lists give a full table. The picture shows all three with small numbers.

![Transpose, outer product and elementwise product: Rows become columns, a stencil lets some values pass, and a multiplication table lets every sender meet every receiver.](../images/21-outer-and-elementwise-products.png)

*What to see: Rows become columns, a stencil lets some values pass, and a multiplication table lets every sender meet every receiver.*

## The maths

$$(W^\top)_ {ij}=W_{ji},\qquad(\mathbf a\odot\mathbf b)_ i=a_i b_i,\qquad(\mathbf a\mathbf b^\top)_ {ij}=a_i b_j$$

Compare the shapes. $\mathbf a^\top\mathbf b$ is one number (the dot product). $\mathbf a\mathbf b^\top$ is a table. The order matters.

An outer product has *rank one*: all its rows are multiples of the same row.

## Worked example

$\mathbf a=(1,2)$, $\mathbf b=(3,4)$. Elementwise: $(3,8)$. Dot product: $11$. Outer product: first row $(3,4)$, second row $(6,8)$.

## In our project

All three appear in [Backpropagation](43-backpropagation.md). $W^\top$ sends the blame backwards through the same connections. $\odot$ with the ReLU slopes wipes out the silent neurons. The outer product $\boldsymbol\delta\mathbf a^\top$ gives the slope of **every** weight at once: the blame of the receiver times the signal of the sender. Dropout is an elementwise product with a random stencil.

## Common trap

In NumPy and PyTorch `*` is elementwise and `@` is the matrix product. If the shapes happen to fit, the wrong one gives no error, only a wrong result.

## Check yourself

$\boldsymbol\delta$ has 64 entries and $\mathbf a$ has 8. What shape has $\boldsymbol\delta\mathbf a^\top$?
<details><summary>Answer</summary>

$64\times8$, exactly the shape of the weight matrix of our first layer.
</details>

---

← [Norms and distances](20-norms-and-distances.md) · [All lessons](../README.md) · [Eigenvalues and conditioning](22-eigenvalues-and-conditioning.md) →
