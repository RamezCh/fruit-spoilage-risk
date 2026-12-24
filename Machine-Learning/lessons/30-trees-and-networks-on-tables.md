# 30. Trees and networks on tables

> Networks rule pictures and text. For tables, trees are still hard to beat.

**The story behind it:** [Deep learning is not all you need](../history/30-trees-and-networks-on-tables.md)  
**The maths behind it:** [Inductive bias](../../Math/lessons/69-inductive-bias.md)

## Intuition

A chisel is good for corners, sandpaper for curves. Neither is "the better tool". It depends on the piece of work.

Trees cut straight, along single columns, with sharp edges. Networks bend smoothly, in all directions. Which one fits depends on how the world made the data.

![Trees and networks on tables: The red dashes are the true border. Boosting is better at the corners, the network is better at the curve.](../images/30-trees-and-networks-on-tables.png)

*What to see: The red dashes are the true border. Boosting is better at the corners, the network is better at the curve.*

## How it works

Why tables often suit trees:
1. **Jumps:** thresholds are common in tables (limits, rules, prices).
2. **Useless columns:** trees simply ignore them. Networks are disturbed by them.
3. **Every column means something.** Mixing "temperature" and "CO₂" at any angle rarely helps.
4. **Little data:** a few thousand rows are enough for trees.

## In our project

| | Boosting | MLP |
|---|---|---|
| Accuracy (3,115 rows) | 99.60 % | 99.34 % |
| Missed `Bad` rows | 4.1 | 10.3 |
| Training | 0.04 s | 1.7 s |
| Prediction | 5.7 ms | 0.45 ms |
| Needs scaling | no | yes |
| Spread in cross-validation | small | larger |

The labels are thresholds along single columns, a home game for trees. It is all the more remarkable how close the network comes.

## When a network is worth it

When tables are combined with pictures or text, with very many rows, when the model must keep learning, or when smooth transitions are needed.

## Common trap

Generalizing from one data set. "Boosting is better than networks" does **not** follow from our project. It was slightly better *here*, and we know why.

## Check yourself

The true border runs diagonally: "Bad if temperature + humidity is above 120". Who has it easier?
<details><summary>Answer</summary>

The network or a linear model. A tree has to imitate the diagonal with many small steps. If you add the sum as a column, the tree needs only one cut.
</details>

---

← [Gradient boosting in practice](29-boosting-in-practice.md) · [All lessons](../README.md) · [Overfitting](31-overfitting.md) →
