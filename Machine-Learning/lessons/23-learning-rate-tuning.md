# 23. Tuning the learning rate

> The one knob you should always turn first. Try powers of ten or three.

**The story behind it:** [ImageNet before the coffee break](../history/23-learning-rate-tuning.md)  
**The maths behind it:** [Gradient descent, batches and the learning rate](../../Math/lessons/44-gradient-descent.md) · [Uniform and log-uniform distributions](../../Math/lessons/12-uniform-and-log-uniform.md)

## Intuition

Adjusting a shower with a long pipe: turn too little and you freeze for ages, turn too much and you jump between ice and fire. The right size of the movement is more important than anything else.

![Tuning the learning rate: Each optimizer has its best cell somewhere else. The curves show what too small, good and restless look like.](../images/23-learning-rate-tuning.png)

*What to see: Each optimizer has its best cell somewhere else. The curves show what too small, good and restless look like.*

## How it works

Try values on a **logarithmic** scale: 0.001, 0.003, 0.01, 0.03, 0.1, 0.3. Then look at the curves:

| Picture | Meaning |
|---|---|
| falls extremely slowly | too small |
| falls quickly, then calm | good |
| falls, then jumps wildly | a little too large |
| grows or becomes `nan` | far too large |

The best rate depends on the optimizer, the batch size and the network. If one of them changes, check again.

## In our project

Best rates out of six, for four optimizers (validation log loss):

| Optimizer | Best rate | Log loss |
|---|---|---|
| SGD | 0.1 | 0.022 |
| SGD + momentum | 0.01 | 0.022 |
| Adam | 0.001 | 0.034 |
| AdamW | 0.1 | 0.029 |

SGD needs a rate **a hundred times** larger than Adam. With 0.001 it had learned almost nothing after 150 epochs. Whoever compares optimizers at a common rate compares the rate and not the optimizers.

The best rate of AdamW is a warning: its curve jumps by a factor of ten, and it won by luck. For the final search we therefore limited the range to 0.001 to 0.03.

## Common trap

The best value lies at the edge of the range you tried. Then the range was too small. Extend it.

## Check yourself

You make the batch four times as large. Should the rate rather go up or down?
<details><summary>Answer</summary>

Rather up. The direction is less noisy and there are fewer steps per epoch. How much exactly must be tested.
</details>

---

← [Automatic differentiation](22-automatic-differentiation.md) · [All lessons](../README.md) · [Choosing an optimizer](24-choosing-an-optimizer.md) →
