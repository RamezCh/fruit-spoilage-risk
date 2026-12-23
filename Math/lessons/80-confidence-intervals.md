# 80. Confidence intervals

> A range built by a method that is right in 95 of 100 cases.

**The story behind it:** [A confidence trick?](../history/80-confidence-intervals.md)

## Intuition

You throw rings at a peg. The peg stands still, the rings fly here and there. With a good technique 95 of 100 rings land around the peg. A **confidence interval** is such a ring: the truth is fixed, and the interval is the thing that varies from sample to sample.

You have only one ring, and you do not know whether it hit. You only know how reliable the *throwing* is. The picture shows 50 throws and marks those that missed.

![Confidence intervals: The truth stands still and the intervals jump around. About 1 in 20 misses it in the long run, here it happened to be 5 of 50.](../images/80-confidence-intervals.png)

*What to see: The truth stands still and the intervals jump around. About 1 in 20 misses it in the long run, here it happened to be 5 of 50.*

## The maths

For an average that is roughly normal:

$$\bar x\pm1.96\cdot SE,\qquad SE=\frac{s}{\sqrt n}$$

1.96, because 95 % of a normal distribution lies within 1.96 standard deviations. For 99 % it is 2.58.

Alternatively take the 2.5 % and 97.5 % quantiles of many bootstrap draws. That works without the normal assumption, see [Bootstrap and confidence intervals](81-bootstrap.md).

For shares near 0 or 1 the simple formula is bad. **Wilson's interval** stays between 0 and 1 and does not collapse to a point at 0 hits.

## Worked example

82 of 255 bananas are Bad: $p=0.322$, $SE=\sqrt{0.322\cdot0.678/255}=0.029$. Interval $0.322\pm0.057$, that is 0.26 to 0.38. The share for oranges (0.47) lies clearly outside.

## In our project

- Share of Bad per fruit: $\pm1.96 SE$ in Section 1.4 of the notebook.
- Difference of the error rates on 3,115 rows: 0.25 points, interval **0.08 to 0.45**. Zero is not inside.
- On 400 rows: 0.20 points, interval −0.20 to 0.68. Zero is inside. That does not prove equality, it only says that this test cannot decide.

## Common trap

"The truth lies in this interval with a probability of 95 %." Strictly speaking the 95 % belong to the *method*, not to the single interval. And overlapping intervals of two groups do not prove that there is no difference. Look at the interval of the **difference**, see [Paired comparison](82-paired-comparison.md).

## Check yourself

How does the width change if you want 99 % instead of 95 %?
<details><summary>Answer</summary>

It grows by the factor $2.58/1.96=1.32$. More certainty costs precision.
</details>

---

← [Standard error and the law of large numbers](79-standard-error.md) · [All lessons](../README.md) · [Bootstrap and confidence intervals](81-bootstrap.md) →
