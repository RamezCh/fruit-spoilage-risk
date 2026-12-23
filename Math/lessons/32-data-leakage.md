# 32. Duplicates and data leakage

> If the test contains something the model has already seen, the score measures memory.

**The story behind it:** [Tanks, moles and a crisis of trust](../history/32-data-leakage.md)

## Intuition

A student gets full marks. Then you learn that three exam questions were in the homework, word for word. The mark is worthless, though nobody cheated on purpose.

Data leak in many ways: exact copies of rows, near copies, preparation steps that used all the data, or a feature that would not exist at prediction time. The picture shows an experiment. The labels are pure coin tosses, so nobody can do better than 50 %. With every row copied once and split at random, a memorizing model reaches about 90 %. It has learned nothing at all.

![Duplicates and data leakage: Nobody can predict coin tosses. With copied rows a memorizing model still scores about 90 %, because it has seen most answers.](../images/32-data-leakage.png)

*What to see: Nobody can predict coin tosses. With copied rows a memorizing model still scores about 90 %, because it has seen most answers.*

## The maths

If every row has one copy and a share $q$ of all rows goes to training, then a test row has its twin in training with probability about $q$. A model that memorizes twins and guesses otherwise reaches

$$\text{accuracy}\approx q+(1-q)\cdot0.5$$

even for random labels.

**Grouped folds** keep related rows together. If $g(i)$ is the group of row $i$, no group may appear on both sides of the split.

## Worked example

$q=0.8$: accuracy $0.8+0.2\cdot0.5=0.9$. Ninety percent, for coin tosses.

## In our project

2,880 of 10,995 raw rows (26 %) were exact copies. We removed them **before** splitting. Then we checked near copies: 64 % of the development rows share fruit, temperature, humidity and light with another row. With these kept together, accuracy did not fall (boosting 99.3 % to 99.5 %). So this kind of leak does not explain our high scores.

What we cannot check: rows from the same recording session resemble each other, and the file does not tell us the sessions.

## Common trap

Only looking for exact copies. Several photos of the same patient, or readings one minute apart, leak just as well.

## Check yourself

You want to predict whether a patient has a disease. One feature is "receives medicine X", which is given only after the diagnosis. Problem?
<details><summary>Answer</summary>

Yes. It reveals the answer and will not be available when you need the prediction, before the diagnosis.
</details>

---

← [Cross-validation](31-cross-validation.md) · [All lessons](../README.md) · [Interactions](33-interactions.md) →
