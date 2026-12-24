# 3. Classification

> Which of the given boxes does this case belong to?

**The story behind it:** [Reading a million envelopes](../history/03-classification.md)  
**The maths behind it:** [Probability and the Bernoulli distribution](../../Math/lessons/08-probability-and-bernoulli.md) · [Decision threshold and costs](../../Math/lessons/71-decision-threshold.md)

## Intuition

A post office sorts letters into pigeonholes. Every letter goes into exactly one. The clerk looks at the address, may hesitate, and decides.

A good classifier works in **two steps**. First it says *how sure* it is for each box: a probability. Then a rule turns this into a decision. Keeping the steps apart is useful, because the decision depends on costs, and the probability does not.

![Classification: Three models separate the same pineapples. The straight line has to cut corners, the curve and the boxes do not.](../images/03-classification.png)

*What to see: Three models separate the same pineapples. The straight line has to cut corners, the curve and the boxes do not.*

## How it works

- **Binary:** two classes. Ours are coded 1 = `Bad` and 0 = `Good`.
- **Multiclass:** several classes, one is right.
- **Multilabel:** several answers may be right at once.

A model draws a **decision boundary** through the space of inputs. On one side it says `Bad`, on the other `Good`. The picture shows how three models draw it for the same points.

## In our project

All models give a probability $P(\text{Bad})$. For accuracy we cut at 0.5:

```python
p = proba(model, X)     # a probability for each row
says_bad = p > .5       # the decision
```

We coded the class we want to find as 1. Then "recall" means "share of the risky rows that we found".

## When to use it, and when not

Do not turn a number into classes without need. "Days until spoiled" is richer than "spoiled within 3 days: yes or no". Our data set only offers the two classes, so we had no choice.

## Common trap

Calling `predict` and throwing the probability away. "Bad with 51 %" and "Bad with 99.9 %" then look the same.

## Check yourself

A photo can contain a dog *and* a ball. Which type is this?
<details><summary>Answer</summary>

Multilabel. The answers do not exclude each other.
</details>

---

← [Supervised learning](02-supervised-learning.md) · [All lessons](../README.md) · [Features, target and rows](04-features-and-target.md) →
