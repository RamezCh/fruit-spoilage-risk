# 29. Random sampling and stratification

> Draw by chance so that nobody can cheat. Draw within each group so that chance cannot cheat you either.

**The story behind it:** [The poll that asked two million people and got it wrong](../history/29-sampling-and-stratification.md)

## Intuition

To taste a soup you do not eat the pot. One spoon is enough, if the soup is stirred. **Random sampling** is the stirring: every row has the same chance.

But chance has moods. A random handful can hold too many Bad rows. **Stratified** sampling prevents that: first split the pot into Good and Bad, then draw the right share from each. In the picture simple random samples wobble around the true share, stratified ones hit it every time.

![Random sampling and stratification: Simple random test sets jump around the true share of Bad. Stratified ones hit it every time.](../images/29-sampling-and-stratification.png)

*What to see: Simple random test sets jump around the true share of Bad. Stratified ones hit it every time.*

## The maths

With simple random sampling the share of Bad in a sample of size $n$ varies with standard deviation

$$\sqrt{\frac{\pi(1-\pi)}{n}}$$

where $\pi$ is the true share. (A small correction applies when the sample is a large part of the population.) With stratification the share is fixed, so this source of variation disappears. For other quantities stratification removes the variation *between* the groups and leaves only the variation *within* them.

## Worked example

With $\pi=0.437$ and a test set of 400, simple sampling gives a standard deviation of $\sqrt{0.437\cdot0.563/400}\approx0.025$. So the share could easily be 0.39 or 0.49. Stratified: 0.4375, the closest value that 400 rows allow.

## In our project

We drew 2,000 of 8,115 rows, stratified by the label, and split them into development and test the same way. All five folds are stratified too. So every model is trained and judged on the same mix, about 44 % Bad.

## Common trap

A random sample from a biased source is still biased. Our rows come from one storage project at 21–27 °C. No way of sampling can add the cold rooms that were never measured.

## Check yourself

Could we have stratified by fruit as well?
<details><summary>Answer</summary>

Yes, by using fruit and label together as groups. It would fix the mix of fruits too. With 2,000 rows chance already keeps it close.
</details>

---

← [Standardization](28-standardization.md) · [All lessons](../README.md) · [Training, validation and test data](30-train-validation-test.md) →
