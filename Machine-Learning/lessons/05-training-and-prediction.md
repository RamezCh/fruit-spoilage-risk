# 5. Training and prediction

> First the model studies, then it works. Two phases with different rules.

**The story behind it:** [The comet that kept its appointment](../history/05-training-and-prediction.md)  
**The maths behind it:** [Gradient descent, batches and the learning rate](../../Math/lessons/44-gradient-descent.md)

## Intuition

A driving student takes lessons for months: slow, expensive, with a teacher. Afterwards every trip is quick and without a teacher. Nobody learns to drive again before each trip.

**Training** (fit) adjusts the model once. **Prediction** (inference) uses the finished model as often as you like. In the picture the left side runs once and the right side a million times.

![Training and prediction: The left side runs once and changes the model. The right side runs as often as you like and changes nothing.](../images/05-training-and-prediction.png)

*What to see: The left side runs once and changes the model. The right side runs as often as you like and changes nothing.*

## How it works

| | Training | Prediction |
|---|---|---|
| Needs labels | yes | no |
| Changes the model | yes | no |
| Happens | rarely | all the time |
| Usually costs | seconds to weeks | milliseconds |

Everything that was *learned* belongs to the model and must be saved with it: the weights, but also the mean and standard deviation used for scaling.

## In our project

```python
model = fit_gb(X_dev, y_dev, seed=0, **BEST_GB)   # training: 0.04 s
p     = proba(model, X_big)                        # prediction: 5.7 ms for 3,115 rows
```

The network needs 1.7 s for training and 0.45 ms for the same prediction. So the order of the two methods is reversed, see [Speed and size](45-speed-and-size.md).

## Common trap

Fitting anything during prediction. Whoever scales new data with *their own* mean gives the model different numbers from the ones it learned with. Use `transform`, never `fit_transform`, on new data, see [Preprocessing pipelines](14-preprocessing-pipelines.md).

## Check yourself

A sensor sends one new row. Why is it impossible to standardize it with its own mean?
<details><summary>Answer</summary>

The mean of a single value is the value itself. The result would always be 0. You need the mean of the training data.
</details>

---

← [Features, target and rows](04-features-and-target.md) · [All lessons](../README.md) · [Parameters and hyperparameters](06-parameters-and-hyperparameters.md) →
