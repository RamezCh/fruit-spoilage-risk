# 64. Dropout

> Send random team members home during practice, so that nobody becomes irreplaceable.

**The story behind it:** [Bank tellers, conspiracies and sex](../history/64-dropout.md)

## Intuition

A football team trains, and in every session a few random players are missing. Nobody can rely on one star. Everybody must learn to be useful with whoever is there. On match day all play, and the team is robust.

In every training step dropout switches off each hidden neuron with a certain probability. A neuron can no longer say "I only work together with number 17". Memorizing single rows needs exactly such fragile conspiracies, and dropout breaks them.

![Dropout: In each training step other neurons are missing, so none can rely on its neighbours. For predictions everybody plays.](../images/64-dropout.png)

*What to see: In each training step other neurons are missing, so none can rely on its neighbours. For predictions everybody plays.*

## The maths

For each neuron and each training row draw a coin $m_j$, which is 1 with probability $1-q$:

$$\tilde a_j=\frac{m_j a_j}{1-q}$$

**Why divide by $1-q$?** To keep the average volume the same:

$$E[\tilde a_j]=\frac{(1-q) a_j}{1-q}=a_j$$

So nothing has to be changed when all neurons are switched on for predictions.

**A second reading.** Every pattern of coins is another, thinner network. With 128 hidden neurons there are $2^{128}$ of them, and they share their weights. Predicting with the full network approximates the average opinion of all of them.

## Worked example

Four activations $(2,1,0,3)$, $q=0.5$, coins $(1,0,1,1)$. Result: $(4,0,0,6)$. The next step draws new coins.

## In our project

The final MLP uses $q=0.2$: every fifth hidden neuron is missing at random. In the stress test with 10 % wrong labels dropout of 0.3 alone brought accuracy from 97.6 % to 99.2 %, as much as early stopping or weight decay. With clean labels it made no clear difference to the log loss.

## Common trap

Forgetting to switch it off for predictions. The same input then gives a different answer each time. In PyTorch that is the job of `model.eval()`.

## Check yourself

Why can the training loss with dropout be *higher* than the validation loss?
<details><summary>Answer</summary>

During training the network plays with missing players. For validation all are present.
</details>

---

← [Weight decay and the L2 penalty](63-weight-decay.md) · [All lessons](../README.md) · [Early stopping](65-early-stopping.md) →
