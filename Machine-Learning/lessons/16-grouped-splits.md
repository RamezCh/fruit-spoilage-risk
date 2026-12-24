# 16. Grouped splits and leakage checks

> Rows that belong together must stay together, or the exam contains the homework.

**The story behind it:** [Who is being tested, the disease or the patient?](../history/16-grouped-splits.md)  
**The maths behind it:** [Duplicates and data leakage](../../Math/lessons/32-data-leakage.md) · [Dependent rows and effective sample size](../../Math/lessons/83-dependent-rows.md)

## Intuition

You want to know whether an app recognises **new** people by their walk. You have 100 recordings each from 20 people. After a random split every person is in training and test. The app learns the *persons*, and the test applauds.

The split must imitate the real use. New person? Then hold out whole persons. New day? Whole days. New room? Whole rooms.

![Grouped splits and leakage checks: In the random split every group with a test row is also known from training. In the grouped split one whole group is new. In our check nothing got worse.](../images/16-grouped-splits.png)

*What to see: In the random split every group with a test row is also known from training. In the grouped split one whole group is new. In our check nothing got worse.*

## How it works

```python
groups = dev.groupby(["fruit", "temp_c", "humidity_pct", "light_lux"]).ngroup()
cv = StratifiedGroupKFold(5, shuffle=True, random_state=42)
for tr, va in cv.split(dev, y, groups=groups): ...
```

`groups` says who belongs together. No group is ever on both sides.

As a **leakage check** run both versions. If the score falls clearly with groups, the random split was too kind.

## In our project

64 % of the development rows share fruit, temperature, humidity and light with another row. So we tested:

| | Boosting | MLP |
|---|---|---|
| random folds | 99.25 ± 0.65 % | 99.44 ± 0.60 % |
| grouped folds | 99.50 ± 0.65 % | 99.69 ± 0.22 % |

No drop. Near-copies *of this kind* do not explain the good result. What we could **not** test: whole recording sessions, because the file has no time and no room number.

## Common trap

Being reassured too quickly. A check only finds the leak it looks for.

## Check yourself

You predict the sales of next month. Which split?
<details><summary>Answer</summary>

By time: train on the past, test on later months. With a random split the model would know the days before and after each test day.
</details>

---

← [Splitting the data in practice](15-splitting-in-practice.md) · [All lessons](../README.md) · [Baseline models](17-baseline-models.md) →
