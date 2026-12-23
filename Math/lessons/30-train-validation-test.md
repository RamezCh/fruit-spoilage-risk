# 30. Training, validation and test data

> Learn on one part, choose on a second, and be judged once on a third.

**The story behind it:** [The prediction that shrank](../history/30-train-validation-test.md)

## Intuition

Homework, mock exam, real exam. If the real exam repeats the homework, a good mark only shows a good memory.

Why is the mock exam not enough? Because we use it to **choose**. Let 100 students guess at random on a test: the best one will look talented. Give the winner a new test and the talent is gone. The picture simulates equally good models that are all scored on the same validation set. On average the winner looks better than it really is. The more models we try, the larger the illusion.

![Training, validation and test data: Every model here has the same true error of 5 %. The more of them we try, the better the winner looks, by luck alone.](../images/30-train-validation-test.png)

*What to see: Every model here has the same true error of 5 %. The more of them we try, the better the winner looks, by luck alone.*

## The maths

Let $\hat R_k$ be the measured loss of model $k$, with $E[\hat R_k]=R_k$. Then

$$E\left[\min_k\hat R_k\right]\le\min_k R_k$$

The minimum of noisy numbers is too optimistic. A test set that played no part in the choice gives an unbiased value again.

How large should it be? The uncertainty of an error rate $e$ is $\sqrt{e(1-e)/n}$, see [Standard error and the law of large numbers](79-standard-error.md). The smaller the error, the more rows are needed to see it.

## Worked example

Error 0.5 %, 400 test rows: we expect 2 mistakes, give or take 1.4. Two models with 0.4 % and 0.7 % cannot be told apart. With 3,115 rows we expect 16 mistakes, give or take 4.

## In our project

1,600 rows for development (training and validation through [Cross-validation](31-cross-validation.md)), 400 for the test, and 3,115 unused rows as a second, larger test. On the small one the methods tie. Only on the large one does boosting's small lead become visible.

## Common trap

Looking at the test result, improving the model, and testing again. From that moment the test set is a validation set.

## Check yourself

Why not use 90 % of the data as a test set to be really sure?
<details><summary>Answer</summary>

Then little is left to learn from. The model would be measured precisely, but it would be a worse model.
</details>

---

← [Random sampling and stratification](29-sampling-and-stratification.md) · [All lessons](../README.md) · [Cross-validation](31-cross-validation.md) →
