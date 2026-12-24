# 47. Probing a model

> Hold everything still, turn one knob, and watch the answer.

**The story behind it:** [The panda that became a gibbon](../history/47-probing-a-model.md)  
**The maths behind it:** [Inductive bias](../../Math/lessons/69-inductive-bias.md) · [Continuous, smooth and piecewise functions](../../Math/lessons/14-continuity-and-piecewise-functions.md)

## Intuition

You do not know what a machine with five knobs does. You leave four alone, turn the fifth slowly and draw the pointer. Then you know this knob, at least for this position of the others.

![Probing a model: In the grey zone there is no data. There each model shows its own character.](../images/47-probing-a-model.png)

*What to see: In the grey zone there is no data. There each model shows its own character.*

## How it works

Invent rows that did not occur, and ask the model:

```python
L = np.linspace(5, 25, 400)
grid = pd.DataFrame({"fruit": "Orange", "temp_c": 23, "humidity_pct": 95,
                     "light_lux": L, "co2_ppm": 340})
p = proba(model, prep.transform(grid))
```

With two knobs you get a map, a **decision surface**. Always draw the real rows on top. Only there does the map rest on experience.

## In our project

**An orange, light from low to high.** All models switch near 13 lux, each in its own way: logistic regression slowly, the network as a smooth S, boosting in steps.

Between about 12.4 and 13.8 lux there was not a single training row. Every model fills the gap **with its own character**. The data do not say who is right.

**A tomato, light and CO₂.** The network draws a curved border, boosting right angles, logistic regression a straight line that nearly ignores CO₂.

## When it is useful

For checking whether the behaviour is plausible, for finding jumps, for showing experts something they can talk about.

## Common trap

Inventing impossible rows: 24 °C with values that never occur together. The model answers, but the answer means nothing, see [Unknown inputs and extrapolation](48-unknown-inputs.md).

## Check yourself

Why are the curves averaged over ten seeds?
<details><summary>Answer</summary>

A single model shows accidental details. The average shows what the method typically does. For boosting several steps of different height arise in this way.
</details>

---

← [Explaining a model](46-explaining-models.md) · [All lessons](../README.md) · [Unknown inputs and extrapolation](48-unknown-inputs.md) →
