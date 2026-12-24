# 29. Gradient boosting in practice

> Five settings, sensible defaults, early stopping. Often the best first choice for tables.

**The story behind it:** [The workhorse in the engine room](../history/29-boosting-in-practice.md)  
**The maths behind it:** [Gradient boosting](../../Math/lessons/54-gradient-boosting.md) · [Shrinkage](../../Math/lessons/57-shrinkage.md) · [Leaf values and split gain](../../Math/lessons/56-leaf-values-and-split-gain.md)

## Intuition

A sculptor starts with a rough block. First big cuts, then smaller and smaller ones. Whoever stops too early has a block, whoever never stops ruins the nose.

![Gradient boosting in practice: The dot marks the best number of trees. Small steps need more of them. Trying 24 settings takes seconds instead of minutes.](../images/29-boosting-in-practice.png)

*What to see: The dot marks the best number of trees. Small steps need more of them. Trying 24 settings takes seconds instead of minutes.*

## How it works

```python
HistGradientBoostingClassifier(
    learning_rate=0.24, max_leaf_nodes=7, min_samples_leaf=10,
    l2_regularization=0.002, max_features=0.75,
    max_iter=600, early_stopping=True, validation_fraction=0.15, n_iter_no_change=20)
```

| Setting | Meaning | If it overfits |
|---|---|---|
| `max_iter` | number of trees | leave it to early stopping |
| `learning_rate` | size of each correction | smaller, then more trees |
| `max_leaf_nodes` | how complicated each tree is | fewer |
| `min_samples_leaf` | how many rows a leaf needs | more |
| `l2_regularization` | caution in small leaves | more |

Order for tuning: shrinkage and leaves first, the rest afterwards.

## In our project

- **With library defaults:** log loss 0.025. **Tuned:** 0.017. Accuracy 99.3 to 99.5 %.
- 24 settings with 5 folds each took **15 seconds** altogether. For the network it was 179.
- **3 leaves** were usually too few, since such a tree combines at most two features.
- With shrinkage 0.3 and 31 leaves the best point came after 23 trees. With 10 % wrong labels, going on to 400 trees raised the loss from 0.12 to 0.33.

## Common trap

Setting the number of trees by hand *and* changing the shrinkage. Both belong together: half the step size needs roughly twice as many trees.

## Check yourself

Does boosting need scaled inputs?
<details><summary>Answer</summary>

No. Only the order of the values counts. We still used the scaled inputs so that all models got the same.
</details>

---

← [Ensembles](28-ensembles.md) · [All lessons](../README.md) · [Trees and networks on tables](30-trees-and-networks-on-tables.md) →
