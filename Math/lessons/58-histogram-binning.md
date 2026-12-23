# 58. Histogram binning

> Sort values into a few boxes and only try cuts between boxes.

**The story behind it:** [How to grow a tree on a mountain of data](../history/58-histogram-binning.md)

## Intuition

You want to divide 1,000 people into short and tall. You could test a border between every two neighbours: 999 candidates. Or you sort people into 20 boxes by height and only test the 19 borders between boxes. You lose almost nothing, and the work is 50 times smaller.

A tree searches for the best cut at every node and for every input. With binning it walks through the rows once, adds up what falls into each box, and then compares only the boxes.

![Histogram binning: Instead of 79 cuts only 7 have to be tried. The best cut lies between the negative and the positive sums.](../images/58-histogram-binning.png)

*What to see: Instead of 79 cuts only 7 have to be tried. The best cut lies between the negative and the positive sums.*

## The maths

For every box $b$ store the sums of slopes and curvatures $G_b=\sum_{i\in b}g_i$ and $H_b=\sum_{i\in b}h_i$. Walk from left to right with running sums. The value of a cut is

$$\frac{G_L^2}{H_L+\lambda}+\frac{G_R^2}{H_R+\lambda}-\frac{(G_L+G_R)^2}{H_L+H_R+\lambda}$$

**The subtraction trick.** Parent = left + right. Compute the boxes for the smaller child only and get the other one by subtraction. That saves at least half of the work.

**Cost per input and node:** about $n+B$ steps with $B$ boxes, instead of sorting and scanning all distinct values.

## Worked example

Four boxes with $G=(-3,-1,2,4)$ and $H=(2,2,2,2)$, $\lambda=0$. Cut in the middle: $G_L=-4$, $G_R=6$, $H_L=H_R=4$. Gain $=\frac{16}{4}+\frac{36}{4}-\frac{4}{8}=12.5$. It is the best of the three cuts.

## In our project

scikit-learn's `HistGradientBoostingClassifier` uses at most 255 boxes per input. Our temperatures have only 7 different values, so nothing is lost there. Together with its efficient code this explains a training time of 0.04 seconds.

## Common trap

Binning can blur a cut-off that lies inside a box. With 255 boxes and 1,360 training rows a box holds only a few rows, so the effect is tiny.

## Check yourself

Why at most 255 boxes and not 1,000?
<details><summary>Answer</summary>

A box number up to 255 fits into a single byte (one value is reserved for missing data). That saves memory and makes the computer much faster.
</details>

---

← [Shrinkage](57-shrinkage.md) · [All lessons](../README.md) · [Averaging models and random features](59-averaging-and-feature-subsampling.md) →
