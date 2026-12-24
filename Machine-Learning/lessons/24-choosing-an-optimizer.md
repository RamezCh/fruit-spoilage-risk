# 24. Choosing an optimizer

> Fast start or careful finish? Compare each one at its own best rate.

**The story behind it:** [A crowded valley](../history/24-choosing-an-optimizer.md)  
**The maths behind it:** [Momentum](../../Math/lessons/46-momentum.md) · [Adam and AdamW](../../Math/lessons/48-adam-and-adamw.md)

## Intuition

Four hikers go down into the valley. One takes even steps, one runs with momentum, two adapt every step to the ground. Who is best? It depends on whether you ask after ten minutes or after two hours.

![Choosing an optimizer: Adam reaches the orange line in half the time and gets worse later. The two others are slower and stay low.](../images/24-choosing-an-optimizer.png)

*What to see: Adam reaches the orange line in half the time and gets worse later. The two others are slower and stay low.*

## How it works

- **SGD:** simple, needs a well-chosen rate.
- **SGD + momentum:** smoother and faster in long valleys.
- **Adam:** its own step size for each weight, works quickly with standard settings.
- **AdamW:** Adam with a clean weight decay.

A fair comparison gives each of them its **own** learning rate and the same number of trials.

## In our project

4 optimizers, 6 rates, 5 folds: 120 trainings.

- **Fast:** Adam fell below a loss of 0.05 after 15 epochs, SGD after 30.
- **Good at the end:** SGD and momentum ended at 0.022. Adam had been just as low around epoch 30 and then **overfitted** to 0.034.
- **No winner:** the spread between the folds was 0.025, larger than every difference.

We chose AdamW with early stopping, because it learns quickly and the stop catches its weakness. This is a decision for convenience, not a proof of superiority. That is what the notebook says.

## A sensible default

AdamW, rate 0.001 to 0.003, early stopping. If the last bit of quality matters and there is time, try SGD with momentum as well.

## Common trap

Judging only by the final value. A curve that falls and rises again was good once. Look at the entire course.

## Check yourself

Momentum 0.9 with rate 0.01 and plain SGD with rate 0.1 gave the same curve. Why?
<details><summary>Answer</summary>

Momentum adds up past steps and thus acts like a rate that is $1/(1-0.9)=10$ times as large.
</details>

---

← [Tuning the learning rate](23-learning-rate-tuning.md) · [All lessons](../README.md) · [Network size and capacity](25-network-size.md) →
