# 37. Model selection

> Choosing among many candidates is a contest with luck in it. Know how much.

**The story behind it:** [An idea on the morning train](../history/37-model-selection.md)  
**The maths behind it:** [Cross-validation](../../Math/lessons/31-cross-validation.md) · [Standard error and the law of large numbers](../../Math/lessons/79-standard-error.md)

## Intuition

24 runners, one race. The winner is good, but he also had a good day. In the next race he will probably run a little slower. The larger the field, the more luck there is in the victory.

![Model selection: The five best settings cannot be told apart. The simulation shows how the best of many equal candidates looks better and better by luck.](../images/37-model-selection.png)

*What to see: The five best settings cannot be told apart. The simulation shows how the best of many equal candidates looks better and better by luck.*

## How it works

- Choose by a metric that fits the purpose, on validation data.
- Look at the **error bar** of the winner. Everything within one standard error is practically a tie.
- Among ties take the *simplest* or cheapest. This is the **one-standard-error rule**.
- Never report the winning validation score as the final result. It is too optimistic. For that there is the test set.

## In our project

The best five settings of the network:

| Rank | Layers | Dropout | Validation log loss |
|---|---|---|---|
| 1 | (64, 64) | 0.2 | 0.0214 |
| 2 | (64, 64) | 0.2 | 0.0233 |
| 3 | (32, 32) | 0 | 0.0253 |
| 4 | (32, 32) | 0 | 0.0255 |
| 5 | (64) | 0.3 | 0.0263 |

The standard error of the winner is **0.0086**. All five lie within it. By the one-standard-error rule we could also have taken the smaller network with one layer. We took the first and said openly that the exact values are partly luck.

The test confirmed the optimism: 0.021 in the search, 0.025 on the 3,115 rows.

## Common trap

Interpreting the winner's settings as a discovery: "dropout must be 0.2". The next four show that it can be done differently.

## Check yourself

You try 1,000 settings instead of 24. What happens to the difference between validation score and test score?
<details><summary>Answer</summary>

It grows. With more candidates the best one is more often a lucky one.
</details>

---

← [Hyperparameter tuning](36-hyperparameter-tuning.md) · [All lessons](../README.md) · [How much data is enough?](38-how-much-data.md) →
