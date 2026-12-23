# 59. Averaging models and random features

> A group is wise if its members make different mistakes. So make them different on purpose.

**The story behind it:** [The weight of an ox](../history/59-averaging-and-feature-subsampling.md)

## Intuition

Ask a hundred people to estimate the weight of an ox. Many are far off, but some too high and some too low, and the average is astonishingly good. It only works if they do **not copy from each other**. A hundred copies of one opinion are one opinion.

The same is true for models. The picture shows how the spread falls when we average more models: quickly if they are independent, and hardly at all if they are alike. That is why one gives each tree only a random part of the inputs to choose from.

![Averaging models and random features: The spread falls only as far as the models differ. In our project ten models together make fewer mistakes than one alone.](../images/59-averaging-and-feature-subsampling.png)

*What to see: The spread falls only as far as the models differ. In our project ten models together make fewer mistakes than one alone.*

## The maths

Average $M$ models, each with variance $\sigma^2$ and correlation $\rho$ between every two of them:

$$\mathrm{Var}\left(\frac1M\sum_m f_m\right)=\rho\sigma^2+\frac{1-\rho}{M}\sigma^2$$

The second part disappears with many models. The first part **remains**. To get further you must lower $\rho$.

For a convex loss the average is never worse than the members are on average (Jensen, see [Second derivative, curvature and convexity](17-second-derivative-and-convexity.md)).

## Worked example

$\sigma^2=1$, 10 models. Independent: 0.10. With $\rho=0.5$: $0.5+0.05=0.55$. More models would not get below 0.5.

## In our project

- Our boosting looks at a random **75 % of the features** at every cut (`max_features=0.75`). It is the setting that won the search. This is also why a seed changes the boosting result.
- We trained 10 models per method and report the *average mistakes of single models*: 20.5 and 12.6. If we average the ten **probabilities** first, 18 and 8 mistakes remain on the same 3,115 rows. We did not use this for our conclusions, but it is a cheap improvement.

## Common trap

Boosting is not averaging. Its trees build on each other and mainly reduce the bias. A random forest averages independent deep trees and reduces the variance.

## Check yourself

Two models are always wrong on the same rows. What does averaging bring?
<details><summary>Answer</summary>

Almost nothing. $\rho\approx1$, so the variance remains.
</details>

---

← [Histogram binning](58-histogram-binning.md) · [All lessons](../README.md) · [Risk and generalization](60-risk-and-generalization.md) →
