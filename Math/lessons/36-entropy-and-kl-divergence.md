# 36. Entropy and KL divergence

> Entropy measures how surprised you will be on average. KL divergence measures the price of believing the wrong thing.

**The story behind it:** [The name that wins every argument](../history/36-entropy-and-kl-divergence.md)

## Intuition

Rare events surprise us, common ones do not. "It rained in the desert" is news. "The sun rose" is not. Give each event a **surprise** of $-\log p$: zero for certain things, large for rare ones.

**Entropy** is the average surprise. A fair coin has the most, a coin that always shows heads has none.

Now suppose you believe in the wrong probabilities. You prepare for sun in a rainy city, and you will be surprised more often than necessary. The *extra* surprise is the **KL divergence**. It is zero only if your beliefs are right.

![Entropy and KL divergence: Rare events surprise us most. A fair coin has the highest average surprise. Wrong beliefs always add an extra cost on top.](../images/36-entropy-and-kl-divergence.png)

*What to see: Rare events surprise us most. A fair coin has the highest average surprise. Wrong beliefs always add an extra cost on top.*

## The maths

$$H(q)=-\sum_k q_k\log q_k,\qquad KL(q\Vert p)=\sum_k q_k\log\frac{q_k}{p_k}\ge0$$

The two add up to the **cross-entropy**, the average surprise when $q$ is true but you believe $p$:

$$-\sum_k q_k\log p_k=H(q)+KL(q\Vert p)$$

The first part cannot be avoided. The second is our mistake. With base 2 the unit is the *bit*, with the natural logarithm the *nat*.

## Worked example

Truth: 90 % Good, 10 % Bad. Entropy $=-(0.9\log0.9+0.1\log0.1)\approx0.325$. If you believe 50/50, the cross-entropy is $\log2\approx0.693$. The KL divergence is the difference, $0.368$.

## In our project

- Always predicting the class share gives a loss of 0.685. That is the entropy of our label. A useful model must be below it.
- In the stress test 10 % of the training labels are wrong. Even a perfect model cannot get below **0.325** on such labels: the number from the example above. See [Label noise](66-label-noise.md).

## Common trap

KL is not a distance. $KL(q\Vert p)$ and $KL(p\Vert q)$ differ. If you call something impossible ($p=0$) and it happens, the divergence is infinite.

## Check yourself

Which has more entropy: a fair coin or a fair die?
<details><summary>Answer</summary>

The die: $\log6\approx1.79$ against $\log2\approx0.69$. More equally likely outcomes mean more uncertainty.
</details>

---

← [Maximum likelihood](35-maximum-likelihood.md) · [All lessons](../README.md) · [Log loss (binary cross-entropy)](37-log-loss.md) →
