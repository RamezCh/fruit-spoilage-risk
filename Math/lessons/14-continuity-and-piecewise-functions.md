# 14. Continuous, smooth and piecewise functions

> Can you draw it without lifting the pen, and does it have corners?

**The story behind it:** [Monsters without a slope](../history/14-continuity-and-piecewise-functions.md)

## Intuition

Draw a curve. If the pen never leaves the paper, the function is **continuous**. If it also has no corners, it is **smooth**. A staircase forces you to lift the pen: it **jumps**.

Many useful functions are glued together from simple pieces. Straight pieces joined at corners give a zigzag. Flat pieces with jumps give a staircase. These two pictures are our two methods: the network is a zigzag, boosting a staircase.

![Continuous, smooth and piecewise functions: Three ways to get from 0 to 1. The network's score is a zigzag and boosting is a staircase.](../images/14-continuity-and-piecewise-functions.png)

*What to see: Three ways to get from 0 to 1. The network's score is a zigzag and boosting is a staircase.*

## The maths

$f$ is continuous at $a$ if $f(x)\to f(a)$ whenever $x\to a$. The two types in this project:

$$\mathrm{ReLU}(x)=\begin{cases}0 & x\lt0\cr x & x\ge0\end{cases}\qquad\qquad T(x)=\begin{cases}w_1 & x\le t\cr w_2 & x\gt t\end{cases}$$

The first is *piecewise linear and continuous*. The second is *piecewise constant* and jumps at $t$. The **indicator** $\mathbf 1[x\gt t]$ is 1 if the statement is true and 0 otherwise, so $T(x)=w_1+(w_2-w_1)\mathbf 1[x\gt t]$.

Sums keep the type: a sum of staircases is a staircase, a sum of zigzags is a zigzag.

## Worked example

A border at 13.1 lux. The staircase jumps from 0 to 1 there. A zigzag has to climb: from 13.0 to 13.2 it needs the slope $1/0.2=5$. For a sharper border it needs a steeper slope, for a perfect one an infinite slope.

## In our project

The labels consist of cut-offs, so they are piecewise constant. That suits boosting. The derivative of a staircase is 0 almost everywhere, so trees cannot be trained by backpropagation. They are built by searching for cuts. ReLU has a corner at 0, where the derivative does not exist. PyTorch simply uses 0 there.

## Common trap

The final probability of our network is smooth in between but not a zigzag: the sigmoid bends the pieces at the end. The *score* before the sigmoid is the piecewise linear function.

## Check yourself

Is $|x|$ continuous? Is it smooth?
<details><summary>Answer</summary>

Continuous yes, smooth no. It has a corner at 0. It is also a sum of two ReLUs: $\mathrm{ReLU}(x)+\mathrm{ReLU}(-x)$.
</details>

---

← [Exponential function and logarithm](13-exponential-and-logarithm.md) · [All lessons](../README.md) · [The cosine](15-cosine.md) →
