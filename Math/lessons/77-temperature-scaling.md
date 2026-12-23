# 77. Temperature scaling

> One knob that makes a model bolder or more modest without changing a single decision.

**The story behind it:** [What a gas and a chatbot have in common](../history/77-temperature-scaling.md)

## Intuition

Some people are often right but talk too loudly: "Absolutely certain!" You do not have to teach them new facts. It is enough to turn down the volume.

That is what the **temperature** does. All scores are divided by the same number $T$. If $T$ is above 1, the probabilities move towards 50 %. Below 1 they move towards the extremes. The order of the rows stays the same, and so does every decision at 0.5. The picture shows the sigmoid for three temperatures.

![Temperature scaling: A high temperature makes all answers more modest, but no dot crosses the line at 0.5. Both of our models would be best slightly above 1.](../images/77-temperature-scaling.png)

*What to see: A high temperature makes all answers more modest, but no dot crosses the line at 0.5. Both of our models would be best slightly above 1.*

## The maths

$$p_T=\sigma\left(\frac zT\right)$$

$T$ is chosen so that the log loss on **validation** data is as small as possible. It is a single parameter, so hardly anything can go wrong. In odds it means

$$\frac{p_T}{1-p_T}=\left(\frac{p}{1-p}\right)^{1/T}$$

Accuracy and AUC do not change, because dividing by $T$ is monotone, see [Ranks and monotone functions](07-ranks-and-monotone-functions.md).

## Worked example

$z=4$, $T=1$: $p=0.982$. $T=2$: $\sigma(2)=0.881$. $T=0.5$: $\sigma(8)=0.9997$.

## In our project

We did **not** use it, because there are too few uncertain rows to gain much. As an illustration only, we searched for the best $T$ on the large test set afterwards: 1.2 for the network and 1.4 for boosting. Both are a little too sure of themselves. The log loss would fall from 0.025 to 0.024 and from 0.019 to 0.017. An honest use would have to choose $T$ on development data.

The same mechanism explains our overfitting curves: a network that already gets everything right can still lower its training loss by multiplying all scores, that is, by lowering its own temperature.

## Common trap

Hoping for better decisions. Temperature scaling repairs the *confidence*, not the *knowledge*.

## Check yourself

What does $p_T$ become if $T$ is huge?
<details><summary>Answer</summary>

0.5 for every row, since $z/T\to0$. Maximum modesty.
</details>

---

← [Calibration and ECE](76-calibration.md) · [All lessons](../README.md) · [Binomial distribution and add-one smoothing](78-binomial-and-smoothing.md) →
