# 62. Bayes' rule and priors

> Start with what you believed, multiply by what the evidence says, and you get what you should believe now.

**The story behind it:** [The papers of a dead minister](../history/62-bayes-rule-and-priors.md)

## Intuition

An alarm goes off. How worried should you be? It depends on two things: how reliable the alarm is, and **how common the danger was to begin with**. Most people forget the second.

Count people instead of probabilities and it becomes simple. The picture shows 1,000 storage rooms, of which 10 have a problem. The alarm finds 9 of them, but it also rings in 50 healthy rooms. So of 59 alarms only 9 are real.

The same rule explains **regularization**. Before seeing data we believe that large weights are unlikely. This belief is the *prior*. The data must be convincing to change it.

![Bayes' rule and priors: Of 59 coloured alarm squares only 9 are real problems. On the right the prior pulls the estimate from the data towards zero.](../images/62-bayes-rule-and-priors.png)

*What to see: Of 59 coloured alarm squares only 9 are real problems. On the right the prior pulls the estimate from the data towards zero.*

## The maths

$$P(A\mid B)=\frac{P(B\mid A)P(A)}{P(B)},\qquad\text{posterior}\propto\text{likelihood}\times\text{prior}$$

Take the weights $\theta$ as unknown. Look for the most probable ones (**MAP**, maximum a posteriori) and take the negative logarithm:

$$\hat\theta=\arg\min_\theta\left[-\log P(\text{data}\mid\theta)-\log P(\theta)\right]$$

With a normal prior $\theta_j\sim N(0,\tau^2)$ the second part is $\frac{1}{2\tau^2}\sum_j\theta_j^2$ plus a constant. That is exactly the **L2 penalty**. A narrow prior means a strong penalty.

## Worked example

Rooms: 1 % have a problem, the alarm finds 90 %, false alarms 5 %. $P(\text{problem}\mid\text{alarm})=\frac{0.9\cdot0.01}{0.9\cdot0.01+0.05\cdot0.99}=\frac{0.009}{0.0585}=0.154$.

## In our project

44 % of our rows are Bad. In a real storage room it may be 1 %. Then the same model would give many more false alarms per real case, and its probabilities would have to be adjusted to the new class share. This is one more reason not to transfer our 99.6 % to practice.

## Common trap

Confusing $P(\text{alarm}\mid\text{problem})=0.9$ with $P(\text{problem}\mid\text{alarm})=0.15$. In court this error is called the *prosecutor's fallacy*.

## Check yourself

What happens to the posterior if the prior is 0?
<details><summary>Answer</summary>

It stays 0, no matter how strong the evidence is. Whoever excludes something completely can never learn otherwise.
</details>

---

← [Overfitting, bias and variance](61-bias-and-variance.md) · [All lessons](../README.md) · [Weight decay and the L2 penalty](63-weight-decay.md) →
