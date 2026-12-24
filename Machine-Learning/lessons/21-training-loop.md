# 21. The training loop

> Guess, measure, trace the blame, adjust. A few lines of code, repeated thousands of times.

**The story behind it:** [Forty neurons, a bomber and a maze](../history/21-training-loop.md)  
**The maths behind it:** [Mini-batches and epochs](../../Math/lessons/45-mini-batches.md) · [Backpropagation](../../Math/lessons/43-backpropagation.md) · [Gradient descent, batches and the learning rate](../../Math/lessons/44-gradient-descent.md)

## Intuition

Learning to throw darts: throw, see how far off you were, work out what went wrong, change your arm a little. Again. Nobody learns it in one throw, and nobody changes everything at once.

![The training loop: Four steps in a circle. With every round the border bends a little better around the points and the loss falls.](../images/21-training-loop.gif)

*What to see: Four steps in a circle. With every round the border bends a little better around the points and the loss falls.*

## How it works

```python
for epoch in range(300):
    model.train()
    for idx in torch.randperm(len(X)).split(64):   # shuffle, cut into batches
        optim.zero_grad()                          # forget the old slopes
        loss = bce(model(X[idx]), y[idx])          # 1 guess  2 measure
        loss.backward()                            # 3 trace the blame
        optim.step()                               # 4 adjust the weights
    model.eval()                                   # check on held-out rows
```

- **Step:** one batch.
- **Epoch:** all rows once.
- After each epoch we look at rows that are not used for training, and remember the best state.

## In our project

1,360 training rows in batches of 64 give 22 steps per epoch. With at most 300 epochs that is at most 6,600 corrections of all 4,801 weights, in less than two seconds.

This one function `train_mlp` was called for every experiment in the notebook, from the 120 optimizer trainings to the final models. One function with parameters instead of ten copied ones means one place for errors.

## Common trap

Forgetting `zero_grad()`. PyTorch **adds** new slopes to the old ones. The loss then behaves strangely, but no error appears.

A useful test: train on 20 rows only. If the loss does not go to almost zero, there is a bug.

## Check yourself

Why shuffle the rows in every epoch?
<details><summary>Answer</summary>

So that the batches are different mixtures each time. In a sorted file one batch might contain only bananas and pull the weights in one direction.
</details>

---

← [Hidden representations](20-hidden-representations.md) · [All lessons](../README.md) · [Automatic differentiation](22-automatic-differentiation.md) →
