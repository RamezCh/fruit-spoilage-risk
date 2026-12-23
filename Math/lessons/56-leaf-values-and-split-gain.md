# 56. Leaf values and split gain

> How much should a box correct, and is it worth cutting it in two?

**The story behind it:** [A competition and a clever formula](../history/56-leaf-values-and-split-gain.md)

## Intuition

All rows in a leaf share one correction $w$. Some want up, some want down. If the wishes agree, the correction may be large. If they contradict each other, it stays near 0.

A cut is worthwhile if it separates the two groups. Before the cut their wishes cancel, afterwards each side can move in its own direction. The **gain** measures how much more the loss falls with two boxes than with one. The picture shows three candidate cuts and the parabola from which the best $w$ is read.

![Leaf values and split gain: A larger λ pulls the best correction towards 0. The cut in the middle has the highest gain, because it separates the opposite wishes.](../images/56-leaf-values-and-split-gain.png)

*What to see: A larger λ pulls the best correction towards 0. The cut in the middle has the highest gain, because it separates the opposite wishes.*

## The maths

With the slopes $g_i=p_i-y_i$, curvatures $h_i=p_i(1-p_i)$ and their sums $G$ and $H$ in the leaf, the loss changes by about

$$Gw+\frac12(H+\lambda)w^2$$

This is a parabola in $w$. Its lowest point and the value there are

$$w^{\ast}=-\frac{G}{H+\lambda},\qquad\text{lowest value}=-\frac12\cdot\frac{G^2}{H+\lambda}$$

So a leaf is worth $\frac{G^2}{H+\lambda}$, up to the factor one half. A cut into L and R gains

$$\frac{G_L^2}{H_L+\lambda}+\frac{G_R^2}{H_R+\lambda}-\frac{(G_L+G_R)^2}{H_L+H_R+\lambda}$$

## Worked example

Four rows, all with $p=0.5$, labels 1, 1, 0, 0. Slopes $-0.5,-0.5,0.5,0.5$, curvatures 0.25. Together: $G=0$, so $w=0$. No correction, no value. Cut in the middle, $\lambda=0$: left $G_L=-1$, $H_L=0.5$, $w=2$. Right $w=-2$. Gain $\frac{1}{0.5}+\frac{1}{0.5}-0=4$.

With $\lambda=0.5$ the left leaf gives only $w=1$, and the gain falls to 2.

## In our project

Every cut of our boosting model was chosen with this formula. The settings act right here: $\lambda=0.002$ is almost nothing, but a leaf must hold **at least 10 rows**, and a tree has at most **7 leaves**. Then the correction is multiplied by the shrinkage 0.24.

## Common trap

Reading $\lambda$ as "the same as weight decay". The idea is the same, but $\lambda$ is compared with $H$, which is at most $n/4$ for a leaf with $n$ rows. It brakes small leaves strongly and large ones hardly at all.

## Check yourself

A leaf holds rows that are already predicted perfectly ($p\approx y$). What are $G$ and $H$, and what does $\lambda$ do?
<details><summary>Answer</summary>

Both are about 0. Without $\lambda$ we would divide 0 by 0. With $\lambda$ the correction is safely 0.
</details>

---

← [Gradient descent in function space](55-functional-gradient-descent.md) · [All lessons](../README.md) · [Shrinkage](57-shrinkage.md) →
