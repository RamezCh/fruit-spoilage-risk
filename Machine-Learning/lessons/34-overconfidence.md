# 34. Overconfidence

> The decisions stay right, but the probabilities become too extreme.

**The story behind it:** [99.6 percent sure that this static is a cheetah](../history/34-overconfidence.md)  
**The maths behind it:** [Temperature scaling](../../Math/lessons/77-temperature-scaling.md) · [Log loss (binary cross-entropy)](../../Math/lessons/37-log-loss.md) · [Calibration and ECE](../../Math/lessons/76-calibration.md)

## Intuition

A quiz candidate is right 99 times out of 100. At first she says "I am fairly sure". Later she bets her house on every answer. Her knowledge has not changed. The one mistake now costs her the house.

![Overconfidence: The one mistake stays one mistake, but it is made with more and more conviction, and so it gets more and more expensive.](../images/34-overconfidence.png)

*What to see: The one mistake stays one mistake, but it is made with more and more conviction, and so it gets more and more expensive.*

## How it works

Once the network gets all training rows right, it can lower the loss in only one way: by calling every answer even *surer*. It multiplies its scores. For correct answers this brings hardly anything, for a wrong new row it costs a fortune:

| Probability given to the truth | Log loss |
|---|---|
| 10 % | 2.3 |
| 1 % | 4.6 |
| 0.01 % | 9.2 |

So accuracy can stand still while the log loss rises. It is overfitting **of the probabilities**.

## In our project

The large network without brakes: the validation loss rises from about 0.02 to 0.058, the accuracy stays at about 99.4 %.

It also explains why the error bars of the network are larger. A few surely wrong rows dominate the mean of the log loss.

## What helps

Early stopping by **log loss** and not by accuracy, moderate brakes, or afterwards *temperature scaling* on validation data.

## Common trap

Looking only at accuracy. It is blind to this.

## Check yourself

Two models make the same single mistake. A gave the truth 20 %, B 0.1 %. What does the mistake cost?
<details><summary>Answer</summary>

A: $-\log0.2=1.6$. B: $-\log0.001=6.9$. More than four times as much for the same mistake.
</details>

---

← [The regularization toolbox](33-regularization-toolbox.md) · [All lessons](../README.md) · [A stress test with wrong labels](35-stress-test-with-noise.md) →
