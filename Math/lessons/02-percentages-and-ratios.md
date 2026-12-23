# 2. Percentages, percentage points and ratios

> Going from 4 % to 5 % is one point more, but a quarter more. Always say which.

**The story behind it:** [A tax of one in a hundred](../history/02-percentages-and-ratios.md)

## Intuition

A shop raises a fee from 4 % to 5 %. The shop says "only one point". The customer says "25 percent more". Both are right, because they measure different things. The **difference** is in percentage points. The **relative change** compares the difference with where you started.

Which one matters depends on the question. In the picture two bars look almost the same when we show what goes right, and very different when we show what goes wrong.

![Percentages, percentage points and ratios: The same two models. On the left the bars look equal, on the right one model makes 1.6 times as many mistakes.](../images/02-percentages-and-ratios.png)

*What to see: The same two models. On the left the bars look equal, on the right one model makes 1.6 times as many mistakes.*

## The maths

For values $a$ (before) and $b$ (after):

$$\text{difference}=b-a,\qquad\text{relative change}=\frac{b-a}{a},\qquad\text{ratio}=\frac ba$$

A relative change of $r$ is undone not by $-r$ but by $\frac{1}{1+r}-1$: plus 25 % is undone by minus 20 %.

## Worked example

Error 0.66 % against 0.40 %. The difference is 0.26 points (0.25 with unrounded values). The ratio is $0.658/0.404\approx1.6$: one model makes about 60 % more mistakes than the other.

## In our project

- Accuracy 99.34 % and 99.60 %: "0.25 percentage points". The same fact as 20.5 against 12.6 mistakes.
- "Boosting trains about 40 times faster" is a ratio: $1.68/0.042\approx40$.
- Permutation importance is a difference in points, not a percentage of anything.

## Common trap

Reporting only the version that sounds better. "60 % more mistakes" and "0.25 points" are both true. Give both, together with the number of rows.

## Check yourself

A price rises by 50 % and then falls by 50 %. Is it back at the start?
<details><summary>Answer</summary>

No. $1.5\cdot0.5=0.75$. It is 25 % below the start, because the second change uses a larger base.
</details>

---

← [Sums, products and argmin](01-sums-products-and-argmin.md) · [All lessons](../README.md) · [Mean, variance and standard deviation](03-mean-and-variance.md) →
