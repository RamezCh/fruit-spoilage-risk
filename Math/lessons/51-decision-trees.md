# 51. Decision trees

> Twenty questions: each answer cuts the world in two.

**The story behind it:** [Two teams, one idea, no contact](../history/51-decision-trees.md)

## Intuition

"Is it an orange? Is the light above 13? Then: Bad." A decision tree asks yes/no questions, each about one input with one cut-off. Every question cuts the space with a straight, axis-parallel line. After a few cuts there are boxes, and in each box the tree gives one answer. A box is called a **leaf**.

How does it choose the questions? It tries every input and every cut-off and takes the one that makes the two sides **purest**: as much Good as possible on one side, as much Bad on the other. Then it repeats this inside each side.

![Decision trees: A single question about light separates Good from Bad for every orange in our development data. Gini is zero for a pure box.](../images/51-decision-trees.png)

*What to see: A single question about light separates Good from Bad for every orange in our development data. Gini is zero for a pure box.*

## The maths

$$T(\mathbf x)=\sum_{j=1}^J w_j \mathbf 1[\mathbf x\in R_j]$$

with boxes $R_j$ and leaf values $w_j$. A common measure of impurity for a node with share $p$ of Bad is the **Gini** value

$$G=2p(1-p)$$

It is 0 for a pure node and 0.5 for an even mix. The gain of a split is the impurity before minus the weighted impurity after.

A tree with $J$ leaves has $J-1$ splits.

## Worked example

Ten rows, 5 Bad: $G=0.5$. A split gives a left side with 4 rows, all Good ($G=0$), and a right side with 6 rows, 5 Bad ($G=2\cdot\frac56\cdot\frac16=0.278$). After: $0.4\cdot0+0.6\cdot0.278=0.167$. The gain is $0.333$.

## In our project

A tiny tree with at most four leaves per fruit reproduces 97 to 100 % of our labels. For oranges a single cut at 13.1 lux is perfect. This was our clue that the labels come from **rules**. A tree is the natural language for rules, which is why boosting has a small advantage here.

## Common trap

A tree that may grow freely puts every row in its own box. It is perfect on the training data and poor on new data. Single trees also change a lot when the data change a little. [Gradient boosting](54-gradient-boosting.md) turns this weakness into a strength.

## Check yourself

Why does a tree not care whether light is in lux or in log lux?
<details><summary>Answer</summary>

Only the order of the values matters for a cut. The logarithm keeps the order, so the same rows end up on each side.
</details>

---

← [Learning-rate schedules and the cosine](50-cosine-schedule.md) · [All lessons](../README.md) · [Gini impurity](52-gini-impurity.md) →
