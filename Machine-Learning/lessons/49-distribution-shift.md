# 49. Distribution shift

> The world changes, the model does not. Test it on what it has never met.

**The story behind it:** [Good in the brochure, blind in the hospital](../history/49-distribution-shift.md)  
**The maths behind it:** [Risk and generalization](../../Math/lessons/60-risk-and-generalization.md) · [Bayes' rule and priors](../../Math/lessons/62-bayes-rule-and-priors.md)

## Intuition

You learned to drive in a small town and rent a car in Naples. The rules are the same, the traffic is not. Your excellent record at home says little about today.

![Distribution shift: On known conditions both models reach 99 %. On a new fruit they can fall below the lazy answer, the red line.](../images/49-distribution-shift.png)

*What to see: On known conditions both models reach 99 %. On a new fruit they can fall below the lazy answer, the red line.*

## How it works

Three kinds of change:

- **Inputs change:** a new sensor, winter instead of summer.
- **Shares change:** suddenly 1 % `Bad` instead of 44 %.
- **The rule changes:** a new kind of banana reacts differently.

A random test set detects **none** of them, because it comes from the same source as the training data.

Therefore: hold back a whole group on purpose and test on it. In operation: watch inputs and results continuously.

## In our project

*Extra experiment (not in the notebook):* we removed one fruit completely from training and tested on it. Average of five seeds:

| Never seen | Known fruits | New fruit: MLP | New fruit: Boosting | Lazy answer |
|---|---|---|---|---|
| Banana | 99.6 % | **36 %** | **47 %** | 65 % |
| Orange | 99.3 % | 74 % | 94 % | 56 % |
| Pineapple | 99.4 % | **45 %** | **36 %** | 51 % |
| Tomato | 99.7 % | 72 % | 74 % | 56 % |

And with temperature: trained on rows up to 24 °C, tested on warmer ones: 74 % (MLP) and 70 % (boosting) instead of 99 %. The lazy answer there would give 62 %.

For bananas and pineapples the models are **worse than guessing**, since they apply the rules of the other fruits. The 99.6 % hold for the world of this file and nowhere else.

## Common trap

Believing that a large test set protects you. 3,115 rows from the same source are still the same source.

## Check yourself

Your model has been in use for a year and gets worse. The code is unchanged. What do you check first?
<details><summary>Answer</summary>

The inputs: have their ranges and shares shifted compared with training? A sensor may have been replaced or have drifted.
</details>

---

← [Unknown inputs and extrapolation](48-unknown-inputs.md) · [All lessons](../README.md) · [Shortcut learning](50-shortcut-learning.md) →
