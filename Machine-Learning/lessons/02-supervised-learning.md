# 2. Supervised learning

> Learning with a teacher: every example comes with the right answer.

**The story behind it:** [Three kinds of iris on a Canadian peninsula](../history/02-supervised-learning.md)  
**The maths behind it:** [Risk and generalization](../../Math/lessons/60-risk-and-generalization.md)

## Intuition

A child points at animals and a parent says "dog", "cat", "dog". After a while the child names a dog it has never met. The parent is the *supervision*.

Without the parent the child could still sort the animals into groups that look alike. That would be **unsupervised** learning. If instead it gets a sweet for good behaviour and has to work out what earned it, that is **reinforcement** learning.

![Supervised learning: The same dots mean different tasks: with given answers, without answers, or with nothing but a reward at the end.](../images/02-supervised-learning.png)

*What to see: The same dots mean different tasks: with given answers, without answers, or with nothing but a reward at the end.*

## How it works

We have pairs $(\mathbf x_i,y_i)$: inputs and the correct answer. We look for a function $f$ with $f(\mathbf x)\approx y$, not only on these pairs but on new ones from the same source.

- $y$ is a category: **classification**, see [Classification](03-classification.md).
- $y$ is a number: **regression**, for example "days until spoiled".

## In our project

Inputs are the fruit and four sensor values. The answer is `Good` or `Bad`. Both main methods and the baseline are supervised. In code the pair is always `X, y`, and every scikit-learn model learns with the same call:

```python
model.fit(X_train, y_train)      # the teacher is y_train
p = model.predict_proba(X_new)   # no teacher any more
```

## When to use it, and when not

You need labels, and labels cost money or time. Without them, start with clustering or anomaly detection. A room that behaves unlike all others can be noticed without anybody labelling it.

## Common trap

Using something as an input that is only known *after* the answer. A column "fruit thrown away on" predicts spoilage perfectly and is useless. This is leakage, see [Grouped splits and leakage checks](16-grouped-splits.md).

## Check yourself

You group customers by shopping behaviour, without any given groups. Supervised?
<details><summary>Answer</summary>

No, that is unsupervised learning (clustering). No correct answers are given.
</details>

---

← [Learning from examples](01-learning-from-examples.md) · [All lessons](../README.md) · [Classification](03-classification.md) →
