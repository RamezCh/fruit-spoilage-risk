# 83. Dependent rows and effective sample size

> A thousand rows that resemble each other can be worth less than a hundred independent ones.

**The story behind it:** [Counting villages instead of people](../history/83-dependent-rows.md)

## Intuition

You want to know the average height of people and measure 100 members of the same family. You have 100 numbers, but not 100 pieces of information. A second family would teach you more than another cousin.

Our sensor sends a reading, and a moment later nearly the same reading again. The table grows, the knowledge hardly. The picture shows it: the more alike the rows in a group are, the fewer **effective** rows remain.

![Dependent rows and effective sample size: Forty rows can be forty opinions or only five. If our rows came in groups of 10 with similarity 0.3 (an assumption), our lead would no longer be certain.](../images/83-dependent-rows.png)

*What to see: Forty rows can be forty opinions or only five. If our rows came in groups of 10 with similarity 0.3 (an assumption), our lead would no longer be certain.*

## The maths

Groups of $m$ rows with the correlation $\rho$ inside a group. The variance of the average grows by the **design effect**:

$$D=1+(m-1)\rho,\qquad n_{\text{eff}}=\frac nD$$

$\rho=0$: $D=1$, all rows count. $\rho=1$: $n_{\text{eff}}=n/m$, only the groups count. The standard error grows by the factor $\sqrt D$.

## Worked example

3,115 rows in groups of 10 with $\rho=0.3$: $D=3.7$, so $n_{\text{eff}}=842$. The error bars become $\sqrt{3.7}=1.92$ times as wide.

The numbers $m$ and $\rho$ are assumed here. For our data we do not know them, see below.

## In our project

The file contains **no** session and no time stamp. We can only see traces. The 1,600 development rows fall into 911 groups with the same fruit, temperature, humidity and light. The largest has 14 rows.

What we did: cross-validation with these groups kept together. The accuracy did not fall. What we could not do: leave out entire sessions. If rows of a session depend on each other, our intervals are **too narrow**. The lead of boosting with its interval from 0.08 to 0.45 points could then no longer be certain. We say so in the report.

## Common trap

Collecting more of the same. If the groups are the bottleneck, only new groups help, not more rows per group.

## Check yourself

You can visit 5 storage rooms with 200 readings each or 50 rooms with 20 readings each. What do you choose?
<details><summary>Answer</summary>

50 rooms. The number of rows is the same, but the readings in a room are similar, and there are ten times as many independent groups.
</details>

---

← [Paired comparison](82-paired-comparison.md) · [All lessons](../README.md) · [Permutation importance](84-permutation-importance.md) →
