# 35. A stress test with wrong labels

> Damage the training data on purpose and see which method survives.

**The story behind it:** [A fuselage in a water tank](../history/35-stress-test-with-noise.md)  
**The maths behind it:** [Label noise](../../Math/lessons/66-label-noise.md)

## Intuition

Before a bridge is opened, one drives heavy lorries onto it. Not because this is normal traffic, but because one wants to know the reserves.

Our labels are suspiciously clean. In the real world people make mistakes. So we make some ourselves and watch.

![A stress test with wrong labels: Red rings mark flipped labels. Without brakes the network learns them by heart. Boosting does the same if it goes on for too long.](../images/35-stress-test-with-noise.png)

*What to see: Red rings mark flipped labels. Without brakes the network learns them by heart. Boosting does the same if it goes on for too long.*

## How it works

```python
def flip(y, seed, rate=0.10):
    r = np.random.RandomState(seed); y = y.copy()
    i = r.rand(len(y)) < rate
    y[i] = 1 - y[i]
    return y
```

The decisive rule: **flip only the training labels**. Validation labels stay clean, otherwise you measure how well the model predicts errors.

For early stopping one must be strict: the rows that decide on stopping come from the training part, so they have wrong labels too. In real life nobody would have clean ones.

## In our project

Every tenth training label wrong:

- Network without brakes: 99.4 → **97.6 %**.
- With early stopping: still **99.2 %**.
- Boosting with 31 leaves: the best point is 45 trees. At 400 trees the loss is almost three times as high.

With clean labels we could hardly have told the brakes apart. The stress test made the difference visible.

## Other stress tests

Leave out a sensor, add noise to the inputs, use less data, hold back a whole group, see [Distribution shift](49-distribution-shift.md).

## Common trap

Transferring the result directly. Real errors are not random. A tired worker confuses *similar* cases, and this is harder than random flips.

## Check yourself

What is the best possible log loss on clean labels if 10 % of the training labels were flipped?
<details><summary>Answer</summary>

About 0.105. The best the model can learn is "90 % sure", and that costs $-\log0.9$.
</details>

---

← [Overconfidence](34-overconfidence.md) · [All lessons](../README.md) · [Hyperparameter tuning](36-hyperparameter-tuning.md) →
