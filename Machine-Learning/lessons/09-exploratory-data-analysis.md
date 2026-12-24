# 9. Exploratory data analysis

> Look before you calculate. A few simple plots find what no score will tell you.

**The story behind it:** [The lady with the diagram, and the dinosaur](../history/09-exploratory-data-analysis.md)  
**The maths behind it:** [Histograms and the normal distribution](../../Math/lessons/04-histograms-and-normal-distribution.md) · [Correlation: Pearson and Spearman](../../Math/lessons/06-correlation.md) · [Quantiles, percentiles and the median](../../Math/lessons/05-quantiles-and-percentiles.md)

## Intuition

Before a hike you look at the map and the sky. It costs five minutes and may save the day. Exploring data is the same: look at ranges, shapes and oddities *before* a model hides them behind one number.

![Exploratory data analysis: Four simple plots, four surprises: a stuck sensor, a warm "cold" store, two groups of light values and two opposite CO₂ patterns.](../images/09-exploratory-data-analysis.png)

*What to see: Four simple plots, four surprises: a stuck sensor, a warm "cold" store, two groups of light values and two opposite CO₂ patterns.*

## How it works

Ask the same questions every time:
1. How many rows, which types, what is missing?
2. What is the range of each column? Is it **plausible**?
3. Which shape: bell, long tail, two groups, a wall?
4. How are the classes distributed, overall and per group?
5. Which columns move together, and does this change **within groups**?

```python
dev.describe()
dev.groupby("fruit")["spoilage_risk"].mean()
```

## In our project

Looking brought more than any model:

- 68 % of the humidity values are exactly 95 %. The sensor is **saturated**.
- "Cold" storage is 21 to 27 °C. It is not cold at all.
- Light has two groups: most rows below 20 lux, some tomatoes above 90.
- CO₂ has almost no correlation with the label. Per fruit it separates the classes well, in *opposite* directions for bananas and pineapples.

## Common trap

Exploring the test data as well. What you have seen influences your choices, even if you do not notice it. We explored the 1,600 development rows only.

A second trap is trusting the correlation table alone, as the CO₂ example shows.

## Check yourself

A temperature column has the mean 24 °C and the minimum −999. What happened?
<details><summary>Answer</summary>

−999 is probably a code for "missing". Treat it as missing, not as a temperature.
</details>

---

← [Labels and ground truth](08-ground-truth.md) · [All lessons](../README.md) · [Data cleaning](10-data-cleaning.md) →
