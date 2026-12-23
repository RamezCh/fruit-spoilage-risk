# 47. Exponential moving averages

> A memory that fades: today counts most, yesterday a little less, last month hardly at all.

**The story behind it:** [From submarines to spare parts](../history/47-moving-averages.md)

## Intuition

You judge a restaurant by all your visits, but the last ones count more. After every visit you mix: 90 % old opinion, 10 % new impression. You do not have to remember the single visits. **One number** is enough.

This is an exponential moving average. The picture shows it as a calm line through nervous data. It also shows its weakness: it lags behind, and in the beginning it is far too low, because it starts at 0. A simple correction repairs this.

![Exponential moving averages: The average starts too low, because its memory begins at zero. The correction repairs this from the first step.](../images/47-moving-averages.png)

*What to see: The average starts too low, because its memory begins at zero. The correction repairs this from the first step.*

## The maths

$$m_t=\beta m_{t-1}+(1-\beta)g_t,\qquad m_0=0$$

Written out, the value from $k$ steps ago has the weight $(1-\beta)\beta^k$. The weights fade geometrically. The memory reaches back about $\frac{1}{1-\beta}$ steps.

The weights add up to only $1-\beta^t$, not to 1. Hence the **bias correction**:

$$\hat m_t=\frac{m_t}{1-\beta^t}$$

## Worked example

$\beta=0.9$ and constant input 1. $m_1=0.1$, $m_2=0.19$, $m_3=0.271$. Corrected: $0.1/0.1=1$, $0.19/0.19=1$, $0.271/0.271=1$. Right from the first step.

## In our project

**Adam** keeps two of them for each of the 4,801 weights: one of the slopes ($\beta_1=0.9$, memory about 10 steps) and one of the squared slopes ($\beta_2=0.999$, memory about 1,000 steps). See [Adam and AdamW](48-adam-and-adamw.md). Without the correction $\hat s$ would be far too small at the start and the first steps far too large.

## Common trap

Momentum in PyTorch is $v=\mu v+g$ without the factor $1-\mu$. It is a fading **sum**, not an average. That is why it multiplies the effective step by $\frac{1}{1-\mu}$, see [Momentum](46-momentum.md).

## Check yourself

How far back does $\beta=0.99$ remember, roughly?
<details><summary>Answer</summary>

About $1/0.01=100$ steps. The weight of a value 100 steps ago is $0.99^{100}=0.37$ of the newest one.
</details>

---

← [Momentum](46-momentum.md) · [All lessons](../README.md) · [Adam and AdamW](48-adam-and-adamw.md) →
