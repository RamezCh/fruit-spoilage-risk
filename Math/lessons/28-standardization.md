# 28. Standardization

> Measure every input in units of its own spread, so that no input shouts louder than the others.

**The story behind it:** [From school marks to Box and Cox](../history/28-standardization.md)

## Intuition

CO₂ is counted in hundreds, temperature in twenties. For a model that multiplies inputs by weights, a change of 10 looks the same in both. But 10 ppm is nothing, while 10 °C is the difference between a cool cellar and a hot day.

Standardizing asks: *how unusual* is this value? Subtract the mean, divide by the standard deviation. The result says how many typical distances the value is from the middle.

It also helps training. The picture shows the loss as a landscape. With raw inputs it is a long narrow canyon and gradient descent bounces between the walls. After scaling it is a round bowl and the way down is direct.

![Standardization: After scaling, temperature and CO₂ use the same ruler. The long valley becomes a round bowl and the path goes straight down.](../images/28-standardization.png)

*What to see: After scaling, temperature and CO₂ use the same ruler. The long valley becomes a round bowl and the path goes straight down.*

## The maths

$$z=\frac{x-\hat\mu}{\hat\sigma}$$

The new variable has mean 0 and standard deviation 1. The shape of the distribution stays the same.

For skewed inputs we first use $x'=\log(1+x)$, which pulls in a long right tail, see [Exponential function and logarithm](13-exponential-and-logarithm.md).

## Worked example

In our development data CO₂ has mean 326.5 and standard deviation 58.8. A reading of 385 ppm becomes $(385-326.5)/58.8\approx0.99$: about one typical distance above average. A temperature of 25 °C with mean 23.8 and deviation 1.3 becomes $0.92$. The two are now comparable.

## In our project

Temperature, humidity and CO₂ are standardized. Light first gets the logarithm. The mean and standard deviation are computed **on the training part of each fold only**. Using all rows would let the validation data leak into training, see [Duplicates and data leakage](32-data-leakage.md).

Trees do not care. A split "CO₂ below 295" and the same split in scaled units put the same rows on each side.

## Common trap

Standardizing does not make data normal. A skewed variable stays skewed, just with mean 0.

## Check yourself

A new reading has $z=6$. What should you suspect?
<details><summary>Answer</summary>

Something unusual: a sensor error, or conditions the model has never seen. Either way its prediction deserves little trust.
</details>

---

← [Skewness and the log transform](27-skewness-and-log-transform.md) · [All lessons](../README.md) · [Random sampling and stratification](29-sampling-and-stratification.md) →
