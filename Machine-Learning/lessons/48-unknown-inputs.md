# 48. Unknown inputs and extrapolation

> Outside its experience a model still answers, just as confidently.

**The story behind it:** [Thirty-one degrees Fahrenheit](../history/48-unknown-inputs.md)  
**The maths behind it:** [Temperature scaling](../../Math/lessons/77-temperature-scaling.md) · [Inductive bias](../../Math/lessons/69-inductive-bias.md)

## Intuition

You ask a tourist in Paris for the way to a street in Tokyo. An honest one says: "I don't know." A model without this sentence in its vocabulary points to the left, friendly and firmly.

![Unknown inputs and extrapolation: The crosses lie far away from everything the models have seen. They answer all the same, and the two do not even agree.](../images/48-unknown-inputs.png)

*What to see: The crosses lie far away from everything the models have seen. They answer all the same, and the two do not even agree.*

## How it works

Classification knows only its classes. "None of them" is not among them. Far away from the training data

- a **network** simply continues its last straight line, and becomes surer and surer,
- a **tree** gives the value of its outermost box, no matter how far outside.

Remedies: define allowed ranges, measure the distance to known rows, or train an additional detector.

```python
ok = grid["temp_c"].between(21, 27) & grid["humidity_pct"].between(74, 95)
```

## In our project

*Extra experiment (not in the notebook):* we invented rows that are far outside. $P(\text{Bad})$, average of ten seeds:

| Invented situation | MLP | Boosting |
|---|---|---|
| Orange, 4 °C, 60 %, 500 lux | 0.00 | 0.73 |
| Banana, 4 °C, 60 %, 0 lux, 2,000 ppm | 0.00 | 0.00 |
| Tomato, 60 °C, 10 %, 12 lux, 0 ppm | 0.00 | 0.09 |
| Pineapple, −20 °C, 95 %, 12 lux, 5,000 ppm | 0.10 | 0.17 |

A tomato at 60 °C is "certainly fine", says the network. For a *real* cold store at 4 °C the two methods contradict each other completely. None of them says "I have never seen that".

Therefore the report states: do not use outside 21 to 27 °C.

## Common trap

Taking a high probability as a sign that the input is familiar.

## Check yourself

The light sensor breaks and constantly reports 0. What does our model do?
<details><summary>Answer</summary>

It answers as usual. 0 lux never occurred in training, the lowest value was 4.2. A simple range check before the model would raise the alarm.
</details>

---

← [Probing a model](47-probing-a-model.md) · [All lessons](../README.md) · [Distribution shift](49-distribution-shift.md) →
