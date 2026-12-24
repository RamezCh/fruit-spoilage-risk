# 52. Reporting results and limits

> Say what you found, how sure you are, and where it stops being true.

**The story behind it:** [A package leaflet for models](../history/52-reporting-limits.md)  
**The maths behind it:** [Confidence intervals](../../Math/lessons/80-confidence-intervals.md) · [Dependent rows and effective sample size](../../Math/lessons/83-dependent-rows.md)

## Intuition

A medicine without a package leaflet would be dangerous, however good it is. For whom is it meant? In what amount? When not at all? A model needs such a leaflet too.

![Reporting results and limits: What a leaflet for our boosting model would look like. The right side is as important as the left one.](../images/52-reporting-limits.png)

*What to see: What a leaflet for our boosting model would look like. The right side is as important as the left one.*

## How it works

A good report answers:
1. **What** was predicted, on which data, from when and where?
2. **How good**, with an error bar, compared with which baseline?
3. **For whom** is it worse?
4. **What was not tested?**
5. **For what must it not be used?**

Write the limits *concretely*. "Further research is needed" does not help anybody. "Not below 21 °C" does.

## In our project

| Claim | Limit |
|---|---|
| Boosting 99.6 % | rows from the same source, a rule is recovered |
| Lead of 0.25 points | about 8 of 3,115 rows, interval assumes independent rows |
| Works for four fruits | fails for a fruit it has never seen, see [Distribution shift](49-distribution-shift.md) |
| Well calibrated | hardly any predictions between 10 and 90 % |

And the most important sentence: the project shows that two methods can recover **the labelling of this data set**. It does not show that they can predict spoilage.

The best next step follows from it: new data with time and room, real cold-store temperatures, and labels based on the condition of the fruit.

## Common trap

Hiding the limits in the last paragraph. They belong next to the number they limit.

## Check yourself

Which sentence is better: "Our model is 99.6 % accurate" or "On 3,115 further rows from the same recordings it was right in 99.6 % of cases"?
<details><summary>Answer</summary>

The second. It says what was measured and does not promise more.
</details>

---

← [Reproducibility](51-reproducibility.md) · [All lessons](../README.md)
