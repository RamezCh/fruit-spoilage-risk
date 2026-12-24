# Very simple rules, and a worrying analysis

**The lesson:** [Baseline models](../lessons/17-baseline-models.md)

**One rule.** In 1993 Robert Holte in Ottawa compared the learning programs of his time with something almost ridiculous: a rule that looks at a **single** feature. On most of the 16 usual data sets it was only a few percentage points worse. The article is called *Very simple classification rules perform well on most commonly used datasets*. It embarrassed the field, because the elaborate programs had hardly ever been compared with it.

**Twenty-five years later.** In 2019 Maurizio Ferrari Dacrema, Paolo Cremonesi and Dietmar Jannach examined neural networks for recommendations. Out of 18 published methods from leading conferences only 7 could be reproduced with reasonable effort. Of these, 6 could often be beaten by comparatively simple procedures, for example "people who are similar to you also liked". The new methods had been compared with weak or badly tuned baselines.

**Why does this happen?** Nobody cheats. One invests months in one's own method and an afternoon in the competitor. The comparison is unfair before it starts.

**An old measure.** Weather services have long demanded *skill*: how much better is the forecast than "like today" or than the average of the last thirty years?

**Sources**

- Ferrari Dacrema, M., Cremonesi, P., & Jannach, D. (2019). Are we really making much progress? A worrying analysis of recent neural recommendation approaches. *RecSys*.
- Holte, R. C. (1993). Very simple classification rules perform well on most commonly used datasets. *Machine Learning*, 11.

---

← [Grouped splits and leakage checks](16-grouped-splits.md) · [All lessons](../README.md) · [Linear models](18-linear-models.md) →
