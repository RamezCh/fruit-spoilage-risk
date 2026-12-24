# 26. Training mode and evaluation mode

> Some parts of a network behave differently while learning. Remember to switch.

**The story behind it:** [The layer with two faces](../history/26-training-and-evaluation-mode.md)  
**The maths behind it:** [Dropout](../../Math/lessons/64-dropout.md)

## Intuition

In training a football team plays with players missing or with weights on their ankles. On match day everything is taken off. Whoever forgets to take off the weights plays below their level and does not know why.

![Training mode and evaluation mode: In training some units are missing. If you forget to switch, the same question gets a different answer each time.](../images/26-training-and-evaluation-mode.png)

*What to see: In training some units are missing. If you forget to switch, the same question gets a different answer each time.*

## How it works

```python
model.train()    # dropout active
model.eval()     # dropout off
```

Two separate switches are often confused:

| | Does what |
|---|---|
| `model.eval()` | changes the **behaviour** of the layers |
| `torch.no_grad()` | does not record slopes, saves memory |

For predictions you want both. The first concerns correctness, the second speed.

## In our project

Our network has a dropout of 0.2. In `train_mlp` we switch to `train()` at the start of every epoch, and to `eval()` before measuring the loss. At the end the model is left in evaluation mode.

This explains a detail in the curves: the recorded training loss is measured **with all units**, after the epoch. The loss during the steps would be higher.

## Common trap

Predictions that change with every call for the same row. This is almost always a forgotten `eval()`. The error is mean, because the program runs and the results are only *a little* worse.

A simple test:

```python
assert np.allclose(proba(model, X), proba(model, X))
```

## Check yourself

Can it make sense to leave dropout on when predicting?
<details><summary>Answer</summary>

Yes, on purpose. If you predict many times with different gaps, the spread shows how unsure the network is (*Monte Carlo dropout*).
</details>

---

← [Network size and capacity](25-network-size.md) · [All lessons](../README.md) · [Trees as readable models](27-trees-as-explanations.md) →
