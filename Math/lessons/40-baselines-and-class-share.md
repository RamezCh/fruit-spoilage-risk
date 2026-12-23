# 40. Baselines and the class share

> Before you praise a model, find out how well the laziest possible answer does.

**The story behind it:** [The tornado that was never forecast](../history/40-baselines-and-class-share.md)

## Intuition

"My app predicts with 98 % accuracy whether you will win the lottery." Of course: it always says no. A number means nothing until you know what is possible **without any skill**.

So we first ask a lazy student who never looks at the inputs. The best he can do with a yes or no is to name the more frequent class. The best he can do with a probability is to name the class share. The picture shows how far each of our models is from him.

![Baselines and the class share: The dotted line is the lazy answer that never looks at the inputs. Only the distance from it is skill.](../images/40-baselines-and-class-share.png)

*What to see: The dotted line is the lazy answer that never looks at the inputs. Only the distance from it is skill.*

## The maths

Let $\pi$ be the share of Bad. The lazy answers give

$$\text{accuracy}=\max(\pi,1-\pi),\qquad\text{log loss}=-\pi\log\pi-(1-\pi)\log(1-\pi),\qquad\text{Brier}=\pi(1-\pi)$$

The second is the entropy of the label. As a score this is the logit $F_0=\log\frac{\pi}{1-\pi}$. **Skill** is what a model adds:

$$\text{skill}=1-\frac{\text{loss of the model}}{\text{loss of the baseline}}$$

## Worked example

$\pi=0.437$: accuracy 0.563, log loss 0.685, $F_0=\log(0.437/0.563)=-0.253$. Boosting with a log loss of 0.019 has the skill $1-0.019/0.685=0.97$.

## In our project

- **Lazy:** 56.3 % accuracy, log loss 0.685.
- **Logistic regression** is our second baseline: the best straight border, 91.8 %.
- Boosting starts literally with $F_0$ and learns only the corrections.
- In the test of starting weights the network with zeros got stuck at 0.685. This told us at once that it had learned the class share and nothing else.

## Common trap

With rare classes accuracy is useless. If 1 % of the rows are Bad, "always Good" reaches 99 %. Look at recall and log loss.

## Check yourself

A model has a log loss of 0.9 on balanced data. Is it better than nothing?
<details><summary>Answer</summary>

No. The lazy answer 0.5 costs 0.693. The model is worse than not looking at the inputs, probably because it is too sure of wrong answers.
</details>

---

← [Logistic regression](39-logistic-regression.md) · [All lessons](../README.md) · [Neurons, layers and the MLP](41-neurons-and-layers.md) →
