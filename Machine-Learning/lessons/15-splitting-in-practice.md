# 15. Splitting the data in practice

> Decide who may see what before you train anything.

**The story behind it:** [A sealed envelope for speech recognition](../history/15-splitting-in-practice.md)  
**The maths behind it:** [Training, validation and test data](../../Math/lessons/30-train-validation-test.md) · [Cross-validation](../../Math/lessons/31-cross-validation.md)

## Intuition

A theatre group rehearses in front of friends and changes the play after every evening. The premiere takes place in front of strangers, once. If the friends sat in the premiere, the applause would mean little.

- **Training data:** the rehearsal.
- **Validation data:** the friends whose reaction you react to.
- **Test data:** the premiere.

![Splitting the data in practice: Each part of the data has one job. The histogram shows how much a single small test depends on the luck of the split.](../images/15-splitting-in-practice.png)

*What to see: Each part of the data has one job. The histogram shows how much a single small test depends on the luck of the split.*

## How it works

How large should each part be? There are two needs:

- Training needs rows to learn.
- The test needs enough **mistakes** to count. With an error rate of 0.5 % a test with 400 rows contains about 2 mistakes. One more or less changes the result by half.

Cross-validation helps with small data: every development row is validation once.

## In our project

| Part | Rows | Job |
|---|---|---|
| `dev` | 1,600 | everything until Section 4, 5-fold cross-validation |
| `test` | 400 | the usual locked test |
| `big_test` | 3,115 | a second locked test, large enough to count mistakes |
| `extra_train` | 3,000 | only for "would more data help?" |

This plan paid off. On 400 rows the two methods could not be told apart, on 3,115 they could.

*Extra experiment (not in the notebook):* we split the 2,000 rows in 60 different random ways. Logistic regression got between **87.8 and 94.3 %**, the same model on the same data. A single small test is a lottery ticket.

## Common trap

Looking at the test result, changing something, testing again. After the second look it is a validation set.

## Check yourself

When is a random split wrong?
<details><summary>Answer</summary>

When rows belong together (same patient, same session) or when you predict the future. Then split by group or by time, see [Grouped splits and leakage checks](16-grouped-splits.md).
</details>

---

← [Preprocessing pipelines](14-preprocessing-pipelines.md) · [All lessons](../README.md) · [Grouped splits and leakage checks](16-grouped-splits.md) →
