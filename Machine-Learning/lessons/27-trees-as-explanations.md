# 27. Trees as readable models

> A small tree is a model you can print, discuss and doubt.

**The story behind it:** [What the soybean doctor could not explain](../history/27-trees-as-explanations.md)  
**The maths behind it:** [Decision trees](../../Math/lessons/51-decision-trees.md) · [Gini impurity](../../Math/lessons/52-gini-impurity.md)

## Intuition

A guessing game: "Is it bigger than a shoe box? Can it fly?" After a few questions you know the answer, and everybody can follow the path.

A small tree is exactly such a list of questions. It may be less accurate than a large model. In return an expert can say: "This question makes no sense."

![Trees as readable models: These two small trees label every orange and every pineapple in our development data correctly.](../images/27-trees-as-explanations.png)

*What to see: These two small trees label every orange and every pineapple in our development data correctly.*

## How it works

```python
t = DecisionTreeClassifier(max_depth=2).fit(X, y)
print(export_text(t, feature_names=names))
```

`max_depth=2` allows at most two questions per path and four leaves. Deeper trees get better on the training data and become unreadable.

## In our project

One tiny tree per fruit was the most important experiment of the whole project:

| Fruit | Rows correct | Main question |
|---|---|---|
| Orange | 100.0 % | light at most 13.1? |
| Pineapple | 100.0 % | light at most 12.2? Then CO₂ at most 383? |
| Tomato | 97.5 % | humidity at most 94.5? Then light |
| Banana | 96.9 % | CO₂ at most 295? Then temperature |

It told us three things *before* any training: the problem is easy, the labels probably come from a rule, and trees will have an advantage.

## When to use it

For exploring, for explaining, for finding leaks. If one question already gives 100 %, look closely at that column.

## Common trap

Trusting a single tree too much. A few different rows can change the first question and thus the entire tree. Several trees together are more stable, see [Ensembles](28-ensembles.md).

## Check yourself

A tree on hospital data gives 100 % with the question "Was medicine X prescribed?". What do you suspect?
<details><summary>Answer</summary>

Leakage. The medicine is probably given only *after* the diagnosis.
</details>

---

← [Training mode and evaluation mode](26-training-and-evaluation-mode.md) · [All lessons](../README.md) · [Ensembles](28-ensembles.md) →
