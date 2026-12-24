# 22. Automatic differentiation

> You write the forward calculation. The computer derives all slopes by itself.

**The story behind it:** [The most useful tool nobody noticed](../history/22-automatic-differentiation.md)  
**The maths behind it:** [Derivative and chain rule](../../Math/lessons/16-derivative-and-chain-rule.md) · [Backpropagation](../../Math/lessons/43-backpropagation.md)

## Intuition

You cook without a recipe but let a camera run. Afterwards you can go through the film backwards and ask at each step: "What would have happened with a pinch more salt here?"

PyTorch films your calculation. Every multiplication and every ReLU is recorded. On `backward()` it plays the film backwards and multiplies the slopes together by the chain rule.

![Automatic differentiation: Numbers run to the right and are recorded. Slopes run back to the left and are multiplied on the way.](../images/22-automatic-differentiation.png)

*What to see: Numbers run to the right and are recorded. Slopes run back to the left and are multiplied on the way.*

## How it works

There are three ways to get a slope:

| Way | Exact? | Effort for 4,801 weights |
|---|---|---|
| by hand | yes | a page of formulas for each new architecture |
| try a small step for each weight | no | 4,801 extra calculations |
| **automatic, backwards** | yes | about as much as 1 to 3 forward runs |

```python
w = torch.tensor(0.5, requires_grad=True)
loss = (w * 2 - 3) ** 2
loss.backward()
w.grad          # -8, exact: 2 * (0.5*2 - 3) * 2
```

## In our project

We wrote the formulas of backpropagation in Section 2.2 to understand them. In the code there is only `loss.backward()`. So we could compare 2 and 8 layers, five initializations and different sizes without deriving a single formula again.

Boosting does not need this. Its two slopes $p-y$ and $p(1-p)$ are known as formulas.

## Common trap

Recording during prediction. That costs memory for nothing. Hence `with torch.no_grad():` in the function `proba`.

## Check yourself

Why does one go backwards and not forwards?
<details><summary>Answer</summary>

There is one loss and thousands of weights. Backwards all slopes come out of a single run. Forwards you would need one run per weight.
</details>

---

← [The training loop](21-training-loop.md) · [All lessons](../README.md) · [Tuning the learning rate](23-learning-rate-tuning.md) →
